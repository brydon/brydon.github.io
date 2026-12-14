"""Finite CUE checks for the cost of a prescribed angle, measured in turns.

Run with Python 3.10+ and NumPy, for example
    python -B simulation.py --json simulation.json
    python -B simulation.py --plan 4:100,8:100,64:100

Rows give sample means and estimated Monte Carlo standard errors. Optional JSON
also includes simultaneous 95% DKW intervals for population medians (all
reported cost and semicircle columns, all sizes) under independent sampling.
The matrices are drawn from Haar U(N) via phase-corrected complex Gaussian QR.
These are genuine finite-dimensional CUE draws in the ideal real-arithmetic
model, computed with binary64 LAPACK. No eigenvalue solver error certificate
or asymptotic claim is made. The angular optimizations are exact for the
returned binary64 angles, with no angular or positional grid.

References
  F. Mezzadri, How to generate random matrices from the classical compact
    groups, section 5, https://arxiv.org/abs/math-ph/0609050
  P. Diaconis and S. Evans, Linear functionals of eigenvalues of random
    matrices, Theorem 2.1(b), https://statistics.berkeley.edu/tech-reports/577
  P. Massart, The tight constant in the Dvoretzky-Kiefer-Wolfowitz inequality,
    https://doi.org/10.1214/aop/1176990746
"""
import argparse
from bisect import bisect_left
from functools import lru_cache
from itertools import combinations_with_replacement
import json
from math import ceil, log, pi, sqrt
import os
from pathlib import Path

# Avoid oversubscription for many moderate-size factorizations.
if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"
import numpy as np

DEFAULT_PLAN = "4:1024,6:1024,8:1024,10:512,12:128,16:1024,32:768,64:512,128:256,256:128,512:160,1024:64"
SCAN_MAX = 12
SEED = 20261214


def cue(n, rng):
    """Return sorted phases and numerical checks, for one Haar U(n) draw."""
    z = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n))
    q, r = np.linalg.qr(z)
    diag = np.diag(r)
    if np.any(diag == 0):
        raise ArithmeticError("Singular Gaussian draw")
    u = q*(diag/np.abs(diag))  # multiply columns, not rows
    ev = np.linalg.eigvals(u)
    phases = np.sort((np.angle(ev)/(2*pi)) % 1.0)
    radial = float(np.max(np.abs(np.abs(ev)-1)))
    trace = float(abs(np.exp(2j*pi*phases).sum()-np.trace(u)))
    if not (radial < 1e-9 and trace < 1e-8):
        raise ArithmeticError("Large unit-circle or trace residual")
    return phases, radial, trace


def integer_lifts(phases):
    """Use the exact dyadic representation of each numerical phase."""
    ratios = [float(x).as_integer_ratio() for x in phases]
    period = max(2, max(d for _, d in ratios))
    xs = sorted((u*(period//d)) % period for u,d in ratios)
    return xs, period


def circle_stats(x, period):
    """Return centered semicircle excess and 4*period times the half-turn cost.

    The complement of a half-open semicircle is another such semicircle.
    A maximum count occurs when the left endpoint is an observed point.
    Let L be the shortest arc spanning b+1 consecutive ranks, n=2b.
    Any pairing contains a pair in that arc, with gap at most L <= 1/2.
    Pairing ranks b apart attains minimal gap L, so D(1/2)=(1/2-L)/2.
    """
    n = len(x)
    b = n//2
    xx = x + [u+period for u in x]
    excess = max(bisect_left(xx, u+period//2)-i for i,u in enumerate(x))-b
    span = min(xx[i+b]-u for i,u in enumerate(x))
    half4 = period-2*span
    assert half4 == max(abs(2*(x[i+b]-x[i])-period) for i in range(b))
    return excess, half4


def zero_turn(x, period):
    """Return 4*period times D(0) from the two adjacent pairings.

    If all gaps are <= h then adjacent pairing works at threshold h. If
    some gap exceeds h, cut there. A feasible matching cannot use that
    gap along a short arc. On the resulting line each odd cut separates
    odd numbers of points, so its gap is crossed and <= h. Pair across
    just these odd cuts. This argument allows equality and tied phases.
    """
    gaps = [v-u for u,v in zip(x,x[1:]+[x[0]+period])]
    return 2*min(max(gaps[::2]),max(gaps[1::2]))


def pairings(ids):
    if not ids:
        yield ()
        return
    i, rest = ids[0], ids[1:]
    for m,j in enumerate(rest):
        for pairs in pairings(rest[:m]+rest[m+1:]):
            yield ((i,j),)+pairs


@lru_cache(None)
def edges(n):
    assert 0<n<=SCAN_MAX and n%2==0
    arr = np.asarray(list(pairings(tuple(range(n)))),dtype=np.intp)
    return arr[:,:,0], arr[:,:,1]


def worst_angle(x, period):
    """Return (4*period*max D, 2*period*one maximizing angle in [0,1/2]).

    A matching with min and max shorter gaps a,b has cost
    max(theta-a,b-theta)/2 on the half-circle. If another interval is
    contained in [a,b], discard [a,b]. Among survivors both endpoints
    strictly increase. Adjacent envelopes switch at (a_i+b_{i+1})/2.
    Check switches plus both endpoints. All numerators are exact integers.
    """
    a = np.array(x,dtype=np.int64 if period<=2**60 else object)
    d = abs(a[:,None]-a[None,:])
    ds = np.minimum(d,period-d)[edges(len(x))]
    lo, hi = ds.min(1), ds.max(1)
    order = np.lexsort((hi,-lo))
    ls, hs = lo[order], hi[order]
    if period <= 2**60:
        keep = np.r_[True, hs[1:] < np.minimum.accumulate(hs[:-1])]
        rs = list(zip(ls[keep][::-1].tolist(), hs[keep][::-1].tolist()))
    else:
        # A phase extremely close to zero might need a large denominator.
        rs = []
        for l,h in zip(ls,hs):
            if not rs or h<rs[-1][1]:
                rs.append((l,h))
        rs.reverse()
    candidates = [(2*rs[0][1],0), (period-2*rs[-1][0],period)]
    candidates.extend((h-l,l+h) for (l,_),(_,h) in zip(rs,rs[1:]))
    return max(candidates)


def validate():
    """Independent checks using direct counts and all affine crossings."""
    for n in (2,4,6):
        for x in combinations_with_replacement(range(6),n):
            excess,half4 = circle_stats(list(x),6)
            assert excess == max(abs(sum((u-t)%6<3 for u in x)-n//2)
                                 for t in range(6))
            costs = []
            for pairs in pairings(tuple(range(n))):
                gaps = [min(abs(x[i]-x[j]),6-abs(x[i]-x[j])) for i,j in pairs]
                costs.append([max(abs(2*d-t) for d in gaps) for t in range(7)])
            # Integer gaps imply all switches have twice-angle integral.
            best = [min(c[t] for c in costs) for t in range(7)]
            worst4,theta2 = worst_angle(x,6)
            assert zero_turn(list(x),6)==best[0]
            assert half4 == best[6] and worst4 == max(best) == best[theta2]
    assert worst_angle([0,1,50,51],100)==(48,50)
    assert worst_angle([0,1,50,51],100)==tuple(k//2**62 for k in
        worst_angle([u*2**62 for u in (0,1,50,51)],100*2**62))
    assert integer_lifts([0,.25,.5,.75])==([0,1,2,3],4)


def summary(values):
    x = np.array(values,dtype=float)
    return {"mean":float(np.mean(x)),
            "se":float(np.std(x,ddof=1)/sqrt(len(x)))}


def metric(values, eps, ceiling):
    # DKW inversion gives a simultaneous interval for each lower median.
    vals = sorted(values)
    m = len(vals)
    ij = [ceil(m*(0.5-eps)),ceil(m*(0.5+eps))]
    lo = vals[ij[0]-1] if ij[0]>0 else 0.0
    hi = vals[ij[1]-1] if ij[1]<=m else ceiling
    return {**summary(vals),"median":vals[ceil(.5*m)-1],
            "median_dkw95":[lo,hi]}


def simulate(n, reps, seed, comparisons):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed,n])))
    powers = sorted({1,2,n,2*n})
    samples = {k:[] for k in powers}
    semi, half, zero, full, fixed = [],[],[],[],[]
    at_half = at_zero = 0
    radial = residual = 0.
    for _ in range(reps):
        phases,err1,err2 = cue(n,rng)
        radial = max(radial,err1)
        residual = max(residual,err2)
        x,period = integer_lifts(phases)
        excess,half4 = circle_stats(x,period)
        zero4 = zero_turn(x,period)
        semi.append(excess/log(n))
        half.append(n*half4/(4*period*log(n)))
        zero.append(n*zero4/(4*period*log(n)))
        fixed.append((bisect_left(x,period//2)-n//2)**2)
        if n<=SCAN_MAX:
            worst4,theta2 = worst_angle(x,period)
            assert worst4>=half4 and worst4>=zero4
            full.append(n*worst4/(4*period*log(n)))
            at_half += int(half4==worst4)
            at_zero += int(zero4==worst4)
        for k in powers:
            samples[k].append(abs(np.exp((2j*pi*k)*phases).sum())**2/min(k,n))

    eps = sqrt(log(2*comparisons/0.05)/(2*reps))
    # Fixed half-circle variance from the CUE Fourier projection kernel.
    var = n/4 - (2/pi**2)*sum((n-k)/(k*k) for k in range(1,n,2))
    row = {
        "n":n,"samples":reps,"dkw_epsilon":eps,
        "semicircle_excess_over_log_n":metric(semi,eps,n/(2*log(n))),
        "n_half_over_log_n":metric(half,eps,n/(4*log(n))),
        "n_zero_over_log_n":metric(zero,eps,n/(4*log(n))),
        "zero_exceeds_half":sum(z>h for z,h in zip(zero,half)),
        "normalized_trace_second_moment_target_1":{str(k):summary(samples[k]) for k in powers},
        "fixed_semicircle_second_moment":{**summary(fixed),"theory":var},
        "max_radial_error":radial,"max_trace_reconstruction_error":residual
    }
    if full:
        row["n_worst_over_log_n"] = metric(full,eps,n/(4*log(n)))
        row["half_is_max"] = at_half
        row["zero_is_max"] = at_zero
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan",default=DEFAULT_PLAN,help="even N:replicates pairs")
    parser.add_argument("--seed",type=int,default=SEED)
    parser.add_argument("--json",type=Path,help="write full diagnostics and medians")
    parser.add_argument("--check-only",action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O so the checks are enabled")
    plan = [tuple(map(int,item.split(":"))) for item in args.plan.split(",")]
    if len({n for n,m in plan})!=len(plan) or any(n<2 or n%2 or m<2 for n,m in plan):
        parser.error("Each even size must appear once and have at least two replicates")
    validate()
    print("Semicircle, opposite ranks and exact all-angle checks passed.")
    if args.check_only:
        return
    comparisons = sum(3+(n<=SCAN_MAX) for n,_ in plan)
    print("Natural logs. Means (sample SE), unpowered Haar U(N), angles in turns.")
    print("   N   draws    excess/log N     N*D(.5)/log N   N*D(0)/log N     N*max D/log N    #D(0)>D(.5)")
    rows = []
    for n,m in plan:
        row = simulate(n,m,args.seed,comparisons)
        rows.append(row)
        def fmt(k):
            item=row.get(k)
            return "%6.4f (%6.4f)"%(item["mean"],item["se"]) if item else "       -       "
        print(f"{n:4d} {m:7d}   {fmt('semicircle_excess_over_log_n')}   "
              f"{fmt('n_half_over_log_n')}   {fmt('n_zero_over_log_n')}   "
              f"{fmt('n_worst_over_log_n')}    {row['zero_exceeds_half']}",flush=True)
    print("Trace checks. Sample average of |tr(U^k)|^2/min(k,N), target 1.")
    for row in rows:
        print(row["n"]," ".join(f"k={k} {v['mean']:.4f} ({v['se']:.4f})"
             for k,v in row["normalized_trace_second_moment_target_1"].items()))
    print("Finite numerical evidence only. SE measures sampling variability.")
    if args.json:
        payload = {"numpy":np.__version__,"seed":args.seed,
          "generator":"PCG64, SeedSequence([seed,n]), standard complex Gaussian QR with phase correction",
          "units":"turns, natural logarithms",
          "semicircle_excess":"max over half-open arcs of length 1/2 of abs(count-N/2)",
          "se":"empirical standard deviation / sqrt(samples), across independent matrices",
          "median_dkw95":"simultaneous DKW via union bound, ideal independent sampling only",
          "dkw_comparisons":comparisons,"scan_max":SCAN_MAX,"results":rows}
        args.json.write_text(json.dumps(payload,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
