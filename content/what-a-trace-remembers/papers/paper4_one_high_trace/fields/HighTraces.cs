// Direct prime-field enumerations in the indicated ranges. Requires .NET 7+.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Numerics;
using System.Threading.Tasks;
using System.Diagnostics;

public sealed class HighTraces {
    readonly int q,g,m,t,B,Q,pad,wide,lanes,nw;
    readonly int[] powers;
    readonly int[,] plus;
    readonly List<int[]>[] primes;
    readonly List<int> heads=new List<int>();
    readonly List<int[]> units=new List<int[]>();
    readonly Stopwatch watch=Stopwatch.StartNew();
    bool[] bad;

    public HighTraces(int field,int genus,int workers){
        q=field;g=genus;m=2*g+1;
        if (!((q==5 && g==5) || (q==7 && (g==4||g==5)) || (q==11 && (g==3||g==4)) || (q==13 && (g==3||g==4)))) throw new ArgumentException();
        nw=Math.Clamp(workers,1,8);
        powers=new int[2*g+1]; powers[0]=1;
        for(int i=1;i<=2*g;i++) powers[i]=powers[i-1]*q;
        Q=powers[g];t=(g+1)/2; B=powers[t];lanes=Vector<short>.Count;
        pad=((B+lanes-1)/lanes)*lanes;wide=Q/B*pad;
        plus=new int[B,B];
        for(int i=0;i<B;i++)for(int j=0;j<B;j++)
            for(int k=0;k<t;k++)plus[i,j]+=((i/powers[k]+j/powers[k])%q)*powers[k];
        primes=new List<int[]>[g+1];
        for(int d=1;d<=g;d++){
            primes[d]=new List<int[]>();
            for(int i=0;i<powers[d];i++){
                var p=Digits(i,d+1);p[d]=1;
                bool ok=true;
                for(int a=1;a<=d/2 && ok;a++)foreach(var z in primes[a])if(Rem(p,z)==0){ok=false;break;}
                if(ok)primes[d].Add(p);
            }
        }
        // For centered f take one representative of the high coefficient
        // tuple under f(x) -> a^{-m} f(ax). Retain a unit for EVERY distinct
        // tuple in its orbit. The low coefficients range freely.
        for(int x=0;x<Q;x++){
            var orbit=new Dictionary<int,int>();
            for(int a=1;a<q;a++){
                int y=0;
                for(int i=0;i<g;i++){
                    int c=x/powers[i]%q;
                    for(int j=(m-g-i)%(q-1);j<q-1;j++) c=c*a%q;
                    y+=c*powers[i];
                }
                orbit[y]=a;
            }
            if(x!=orbit.Keys.Min())continue;
            heads.Add(x);units.Add(orbit.Values.ToArray());
        }
        if(units.Sum(u=>u.Length)!=Q)throw new Exception();
    }
    int[] Digits(int x,int n){
        var c=new int[n]; for(int i=0;i<n;i++){c[i]=x%q;x/=q;}return c;
    }
    int Rem(int[] a,int[] p){
        int d=p.Length-1;int[] b=(int[])a.Clone();
        for(int i=b.Length-1;i>=d;i--){
            int h=b[i]%q;if(h==0)continue;
            for(int j=0;j<d;j++)b[i-d+j]+=(q-h)*p[j];
        }
        int y=0;for(int i=d-1;i>=0;i--)y=y*q+(i<b.Length?b[i]%q:0);return y;
    }
    int Add(int i,int j){return plus[i/B,j/B]*B+plus[i%B,j%B];}
    int Pack(int[] c,int offset,int degree){
        int v=0;
        for(int j=g-1;j>=0;j--){
            int k=offset+j-degree;
            v=v*q+(k>=0&&k<c.Length?c[k]%q:0);
        }
        return v;
    }
    void Sieve(){
        // Enumerate multiples P^2 b by incrementally adding shifted copies
        // of P^2. Centering fixes the penultimate coefficient of b.
        bad=new bool[Q*Q];
        for(int d=1;d<=g;d++)foreach(var p in primes[d]){
            var square=new int[2*d+1];
            for(int i=0;i<=d;i++)for(int j=0;j<=d;j++)square[i+j]+=p[i]*p[j];
            int n=m-2*d;
            int[] lo=new int[n+1],hi=new int[n+1];
            for(int j=0;j<=n;j++){lo[j]=Pack(square,0,j);hi[j]=Pack(square,g,j);}
            int a=lo[n],b=hi[n];
            int pen=(q-square[2*d-1]%q)%q;
            for(int i=0;i<pen;i++){a=Add(a,lo[n-1]);b=Add(b,hi[n-1]);}
            Mark(n-2,a,b,lo,hi);
        }
    }
    void Mark(int j,int a,int b,int[] lo,int[] hi){
        if(j<0){bad[b*Q+a]=true;return;}
        for(int l=0;l<q;l++){
            Mark(j-1,a,b,lo,hi);
            if(l<q-1){a=Add(a,lo[j]);b=Add(b,hi[j]);}
        }
    }
    void Accumulate(int[] p,short[] dest,short[] even){
        int d=p.Length-1,N=powers[d];
        // Squares in F_q[x]/P determine the character.
        short[] chi=new short[N];Array.Fill(chi,(short)(-d));
        for(int x=1;x<N;x++){
            var c=Digits(x,d);var sq=new int[2*d-1];
            for(int i=0;i<d;i++)for(int j=0;j<d;j++)sq[i+j]+=c[i]*c[j];
            chi[Rem(sq,p)]=(short)d;
        }
        chi[0]=0;
        var table=new short[N*pad];var tab2=even==null?null:new short[N*pad];
        int[] low=new int[B]; for(int x=0;x<B;x++)low[x]=d>=t?x:Rem(Digits(x,t),p);
        for(int i=0;i<N;i++)for(int j=0;j<B;j++){
            var c=chi[Add(i,low[j])];table[i*pad+j]=c;
            if(even!=null)tab2[i*pad+j]=(short)Math.Abs(c);
        }
        int[] shifts=new int[Q/B];
        for(int j=0;j<shifts.Length;j++)shifts[j]=Rem(Digits(B*j,g),p);
        // 2^15 exceeds every sum of prime degrees for d<=g.
        int idx=0;
        foreach(int x in heads){
            var ah=Digits(x*Q,m+1);ah[m]=1;
            int r=Rem(ah,p);
            for(int j=0;j<shifts.Length;j++){
                int off=Add(r,shifts[j])*pad;
                for(int k=0;k<pad;k+=Vector<short>.Count){
                    (new Vector<short>(dest,idx+k)-new Vector<short>(table,off+k)).CopyTo(dest,idx+k);
                }
                if(even!=null)for(int k=0;k<pad;k+=Vector<short>.Count){
                    (new Vector<short>(even,idx+k)-new Vector<short>(tab2,off+k)).CopyTo(even,idx+k);
                }
                idx+=pad;
            }
        }
    }
    void Log(string s){Console.WriteLine(watch.Elapsed.ToString()+" "+s);}
    public void Run(string filename){
        Log($"q={q}, g={g}, {heads.Count} head representatives, {lanes} lanes");
        Sieve();Log("sieve complete");
        int size=wide*heads.Count;
        short[][] odd=new short[g+1][],even=new short[g+1][];
        var opts=new ParallelOptions{MaxDegreeOfParallelism=nw};
        for(int d=1;d<=g;d++){
            bool dbl=2*d<=g;
            int jobs=Math.Min(primes[d].Count,dbl?2:nw);
            var parts=new short[jobs][];var squares=new short[jobs][];
            Parallel.For(0,jobs,opts,k=>{
                parts[k]=new short[size]; if(dbl)squares[k]=new short[size];
                for(int i=k;i<primes[d].Count;i+=jobs)Accumulate(primes[d][i],parts[k],squares[k]);
            });
            odd[d]=parts[0];even[d]=squares[0];
            for(int k=1;k<jobs;k++){
                for(int j=0;j<size;j+=lanes){
                    (new Vector<short>(parts[0],j)+new Vector<short>(parts[k],j)).CopyTo(parts[0],j);
                    if(dbl)(new Vector<short>(squares[0],j)+new Vector<short>(squares[k],j)).CopyTo(squares[0],j);
                }
                parts[k]=null;squares[k]=null;
            }
            Log($"degree {d}, {primes[d].Count} primes");
        }
        Int128[,,] partial=new Int128[heads.Count,2*q+2,4];
        Parallel.For(0,heads.Count,opts,i=>{
            long[] a=new long[2*g+1],b=new long[2*g+q+1];a[0]=1;a[2*g]=Q;
            int[] weights=new int[2];
            foreach(int u in units[i]){
                int j=1;for(int r=0;r<(q-1)/2;r++)j=(j*u)%q;
                weights[j==1?0:1]+=q;
            }
            for(int x=0;x<Q;x++){
                if(bad[heads[i]*Q+x])continue;
                int pos=i*wide+(x/B)*pad+x%B;
                for(int k=1;k<=g;k++){
                    long y=odd[k][pos];
                    for(int d=1;2*d<=k;d++)if(k%d==0)y+=((k/d)%2==0?even[d][pos]:odd[d][pos]);
                    b[k]=y;
                    for(int j=1;j<k;j++)y+=a[j]*b[k-j];
                    if(y%k!=0)throw new Exception("Newton divisibility");
                    a[k]=-y/k;a[2*g-k]=a[k]*powers[g-k];
                }
                for(int k=g+1;k<b.Length;k++){
                    long y=k<=2*g?k*a[k]:0;
                    for(int j=1;j<=2*g && j<k;j++)y+=a[j]*b[k-j];b[k]=-y;
                }
                for(int side=0;side<2;side++){
                    Int128 w=weights[side];int sign=1-2*side;int label=q+1-sign*(int)b[1];
                    partial[i,label,0]+=w;
                    for(int j=1;j<=3;j++)partial[i,label,j]+=w*(j==2?1:sign)*b[2*g+q-3+j];
                }
            }
        });
        long count=0;
        using(var sw=new StreamWriter(filename)){
            sw.WriteLine("points,count,sum_low,sum_middle,sum_high");
            for(int k=1;k<=2*q+1;k++){
                Int128[] sums=new Int128[4];
                for(int j=0;j<4;j++)for(int i=0;i<heads.Count;i++)sums[j]+=partial[i,k,j];
                count+=(long)sums[0];sw.WriteLine(k+","+String.Join(",",sums));
            }
        }
        if(count!=(q-1L)*Q*Q)throw new Exception("family size mismatch");
        Log($"done, {count} models");
    }
}
