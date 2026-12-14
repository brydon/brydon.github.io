"""Complementary check of the limit, Python 3 with NumPy. No pairing assumption for the proxy.
The exact full angular cost is NOT evaluated here. Run check.py for exact small scans.
"""
import numpy as np
from check import scan_cdf
rng = np.random.default_rng(20261214)
def height(x, q):
    # The largest half-open semicircle starts at a point. Include the left endpoint.
    y = np.sort((x * (q//2)) % 1)
    counts = np.searchsorted(np.concatenate((y,y+1)), y+0.5) - np.arange(y.size)
    return (counts.max()-y.size/2) / (q*np.sqrt(y.size))

def experiment(n, reps):
    proxy = np.empty(reps)
    exact = np.empty(reps)
    half = np.empty(reps)
    for i in range(reps):
        x = np.sort(rng.random(n))
        half[i] = height(x, 2)
        exact[i] = np.max(np.abs(x[n//2:]-x[:n//2]-.5)) * np.sqrt(n)/2
        proxy[i] = max(half[i],*(height(x,q) for q in (4,8,16,32)))
    threshold=0.5
    frac=np.mean(proxy<=threshold)
    print('N=%d, trials=%d, median abs(half-turn cost minus proxy)=%.5f, proxy CDF(.5)=%.5f, sampling SE=%.5f' %
       (n,reps,np.median(abs(exact-half)),frac,np.sqrt(frac*(1-frac)/reps)))
print('Only the scaled half-turn cost is an exact matching calculation.')
print('Full limiting worst-gap CDF(.5)=%.9f. The finite proxy uses q=2,4,8,16,32.'%scan_cdf(0.5)[0])
for n in [64,256,1024,4096]:
    experiment(n,2000)
