// Exact kernel sums over F5, with a fixed subset of the six rational branch points.
// Compile with PowerShell 7 Add-Type. No unsafe code or external libraries.
using System;
using System.IO;
using System.Linq;
using System.Numerics;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading.Tasks;

public sealed class Kernels {
    static readonly int[] q = Enumerable.Range(0,14).Select(i=>(int)Math.Pow(5,i)).ToArray();
    static readonly int[] chi={0,1,-1,-1,1};
    static readonly int[] inv={0,1,3,2,4};
    static readonly List<int[]>[] ps=new List<int[]>[8];
    static readonly int[] add=new int[625*625], low=new int[125*125];
    static int Plus(int a,int b){return add[(a/625)*625+b/625]*625+add[(a%625)*625+b%625];}
    static int[] Dig(int a, int m){
        int[] A=new int[m]; for(int i=0;i<m;i++){A[i]=a%5;a/=5;}return A;
    }
    static int Enc(int[] A,int l){int x=0;for(int i=l-1;i>=0;i--)x=x*5+A[i]%5;return x;}
    static int Eval(int[] A,int x){int s=0;for(int i=A.Length-1;i>=0;i--)s=(s*x+A[i])%5;return s;}
    static int[] Mul(int[] a,int[] b){
        var c=new int[a.Length+b.Length-1];
        for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length;j++)c[i+j]+=a[i]*b[j];
        for(int i=0;i<c.Length;i++)c[i]%=5;
        return c;
    }
    static int Rem(int[] a,int[] P){
        int d=P.Length-1;
        for(int i=a.Length-1;i>=d;i--){
            int c=(5-a[i]%5)%5;
            if(c!=0)for(int j=0;j<d;j++)a[i-d+j]+=c*P[j];
        }
        return Enc(a,Math.Min(d,a.Length));
    }
    static Kernels(){
        for(int i=0;i<625;i++)for(int j=0;j<625;j++){
            int c=0;
            for(int k=0;k<4;k++)c+=((i/q[k]+j/q[k])%5)*q[k];
            add[i*625+j]=c;
            if(i<125 && j<125)low[i*125+j]=c;
        }
        for(int d=1;d<=7;d++){
            ps[d]=new List<int[]>();
            for(int i=0;i<q[d];i++){
                var P=Dig(i+q[d],d+1); bool ok=true;
                for(int j=1;2*j<=d&&ok;j++)foreach(var r in ps[j])
                    if(Rem((int[])P.Clone(),r)==0){ok=false;break;}
                if(ok)ps[d].Add(P);
            }
            if(Enumerable.Range(1,d).Where(k=>d%k==0).Sum(k=>k*ps[k].Count)!=q[d])throw new Exception("primes");
        }
    }
    // Shift S=(r-P*I)/D, where I interpolates r/P on F5, D=x^5-x.
    // Therefore H=r+D*B and D*(B+S) are equal modulo P.
    static int[] Shift(int[] P,int[] r,bool neg=false){
        var a=new int[P.Length+4]; var I=new int[5];
        for(int x=0;x<5;x++){
            int u=inv[Eval(P,x)]*Eval(r,x)%5;
            // 1-(X-x)^4 has coefficients 1-x^4, -x^3, -x^2, -x, -1.
            int t=u;
            I[0]+=u;
            for(int j=4;j>=0;j--){I[j]+=5-t;t=t*x%5;}
        }
        for(int i=0;i<5;i++){
            a[i]+=r[i];
            for(int j=0;j<P.Length;j++)a[i+j]+=(5-I[i]%5)*P[j];
        }
        int[] s=new int[P.Length-1];
        for(int i=a.Length-1;i>=5;i--){
            int v=a[i]%5;
            s[i-5]=neg?(5-v)%5:v;a[i-4]+=v;
        }
        for(int i=0;i<5;i++)if(a[i]%5!=0)throw new Exception("shift");
        return s;
    }
    // Even powers of chi record nondivisibility, odd powers use chi itself.
    static sbyte[] Character(int[] P,int sign){
        int d=P.Length-1,N=q[d];
        var c=new sbyte[N];
        if(d==7){
            // (5^7-1)/4 is prime. x mod P generates the quotient by F5*.
            int[] tmp=new int[5];
            for(int a=0;a<5;a++){
                int t=0;
                for(int i=d-1;i>=0;i--)t=t*5+(5-P[i]*a%5)%5;
                tmp[a]=t;
            }
            int y=1,v=sign;
            for(int i=0;i<(N-1)/4;i++){
                int z=Plus(y,y);c[y]=(sbyte)v;c[z]=(sbyte)-v;
                z=Plus(z,y);c[z]=(sbyte)-v;c[Plus(z,y)]=(sbyte)v;
                y=Plus((y%(N/5))*5,tmp[y/(N/5)]);
                v*=chi[P[0]];
            }
            if(c.Count(x=>x!=0)!=N-1)throw new Exception("generator");
        }else{
            Array.Fill(c,(sbyte)-sign);c[0]=0;
            for(int x=1;x<N;x++){
                var z=Dig(x,d);
                c[Rem(Mul(z,z),P)]=(sbyte)sign;
            }
        }
        return c;
    }
    readonly int f,R,h,len,Q,B,pad,wide,size,nw;
    readonly int[][] row,r;
    readonly bool[] bad;
    readonly Stopwatch watch=Stopwatch.StartNew();
    readonly ParallelOptions opts;
    static void Log(string x){Console.WriteLine(x);}
    Kernels(int[][] rows,int workers){
        row=rows;r=rows.Select(t=>t.Skip(4).ToArray()).ToArray();
        f=row[0][0];R=row[0][1];h=(f+R-2)/2;
        len=f-5;Q=q[Math.Max(0,len)];B=Math.Min(125,Q);
        pad=B==125?128:B;wide=Q/B*pad;size=wide*row.Length;
        nw=workers;opts=new ParallelOptions{MaxDegreeOfParallelism=nw};
        bad=new bool[Q*row.Length];
    }
    // For a square factor P^2, generate all B=-S+P^2*C.
    void Mark(int s,int j,int v,int[] p){
        if(j<0){bad[s*Q+v]=true;return;}
        for(int i=0;i<5;i++){
            Mark(s,j-1,v,p);if(i<4)v=PlusWide(v,p[j]);
        }
    }
    static int PlusWide(int x,int y){return Plus(x%78125,y%78125)+78125*add[x/78125*625+y/78125];}
    void Sieve(){
        Parallel.For(0,row.Length,opts,i=>{
            for(int d=2;d*2<=f;d++)foreach(var P in ps[d]){
                var p=Mul(P,P);
                if(len<0){if(Rem((int[])r[i].Clone(),p)==0)bad[i]=true;continue;}
                var z=Shift(p,r[i],true);
                if(2*d>len){
                    if(z[len]==1 && z.Skip(len+1).All(x=>x==0))bad[i*Q+Enc(z,len)]=true;
                }else{
                    int m=len-2*d;var coeff=new int[m];
                    int b=Enc(p,p.Length);
                    for(int j=0;j<m;j++)coeff[j]=b*q[j];
                    Mark(i,m-1,PlusWide(Enc(z,z.Length),b*q[m]%Q),coeff);
                }
            }
        });
    }
    static int[] HShift(int[] P,int len,int B){
        int Q=q[Math.Max(0,len)];
        int[] v=new int[Q/B];
        if(len<0)return v;
        // B0 is the block length. Monic free polynomial is x^len+B0*j+low.
        int[] pow=new int[len+1];
        for(int k=0;k<=len;k++)pow[k]=Rem(Dig(q[k],len+1),P);
        v[0]=pow[len];
        for(int j=1;j<v.Length;j++){
            int a=j*B,k=0;while(a%5==0){k++;a/=5;}
            v[j]=Plus(v[j-q[k]/B],pow[k]);
        }
        return v;
    }


    void Symbols(int[] P,sbyte[] dest,sbyte[] abs,sbyte[] table){
        int d=P.Length-1,N=q[d];
        int sign=1;
        for(int i=Math.Max(R-1,0);i<5;i++)sign*=chi[Eval(P,i)];
        var c=Character(P,-sign);
        var shifts=HShift(P,len,B);
        if(d>=3 && B==125){
            for(int j=0;j<N;j+=125){
                for(int m=0;m<125;m++){
                    int l=(j+m)*128,i0=m*125;
                    for(int i=0;i<125;i++)table[l+i]=c[j+low[i0+i]];
                }
            }
        }else{
            for(int j=0;j<N;j++)for(int i=0;i<B;i++)table[j*pad+i]=c[Plus(j,Rem(Dig(i,3),P))];
        }
        int off=0;
        for(int t=0;t<row.Length;t++){
            int v=Enc(Shift(P,r[t]),d);
            for(int j=0;j<shifts.Length;j++){
                int ind=Plus(v,shifts[j])*pad;
                if(pad==128){
                    for(int k=0;k<128;k+=Vector<sbyte>.Count){
                        var z=new Vector<sbyte>(table,ind+k);
                        (new Vector<sbyte>(dest,off+k)+z).CopyTo(dest,off+k);
                        if(abs!=null)(new Vector<sbyte>(abs,off+k)-Vector.Abs(z)).CopyTo(abs,off+k);
                    }
                }else for(int i=0;i<B;i++){
                    dest[off+i]+=table[ind+i];
                    if(abs!=null && table[ind+i]!=0)abs[off+i]--;
                }
                off+=pad;
            }
        }
    }
    void Summation(int d,short[] y,short[] a){
        int jobs=Math.Min(nw,ps[d].Count);
        const int batch=120;
        var parts=new sbyte[jobs][];var even=new sbyte[jobs][];
        var tables=new sbyte[jobs][];
        for(int j=0;j<jobs;j++){
            parts[j]=new sbyte[size];
            if(a!=null)even[j]=new sbyte[size];
            tables[j]=new sbyte[pad*q[d]];
        }
        for(int lo=0;lo<ps[d].Count;lo+=jobs*batch){
            int hi=Math.Min(lo+jobs*batch,ps[d].Count);
            Parallel.For(0,jobs,opts,j=>{
                Array.Clear(parts[j]);
                if(a!=null)Array.Clear(even[j]);
                for(int i=lo+j;i<hi;i+=jobs)Symbols(ps[d][i],parts[j],even[j],tables[j]);
            });
            Parallel.For(0,(size+16383)/16384,opts,t=>{
                int end=Math.Min(size,(t+1)*16384);
                for(int j=0;j<jobs;j++)for(int i=t*16384;i<end;i++){
                    y[i]+=parts[j][i];
                    if(a!=null)a[i]+=even[j][i];
                }
            });
            if(d>=7)Log($"   {f}/{R} {hi}/{ps[d].Count} {watch.Elapsed}");
        }
    }
    void Run(StreamWriter sw){
        int top=29;
        Sieve();
        Log($"free {f} R {R} h {h} orbits {row.Length}, tested {bad.Length} sieve {watch.Elapsed}");
        short[][] odd=new short[h+1][],even=new short[h+1][];
        for(int d=2;d<=h;d++){
            odd[d]=new short[size];
            if(2*d<=h)even[d]=new short[size];
            Summation(d,odd[d],even[d]);
            if(d>=5)Log($"   degree {d} {watch.Elapsed}");
        }
        var partial=new Int128[row.Length,top+1];
        Parallel.For(0,row.Length,opts,t=>{
            long[] b=new long[top+1],a=new long[2*h+1];a[0]=1;
            int delta=row[t][3],sgn=delta<0?-1:1;
            var one=new int[h+1];
            for(int k=1;k<=h;k++)one[k]=k%2==0?R-6:-delta;
            checked {
                for(int j=0;j<Q;j++){
                    if(bad[Q*t+j])continue;
                    int pos=t*wide+j/B*pad+j%B;
                    for(int k=1;k<=h;k++){
                        long v=one[k];
                        for(int d=2;d<=k;d++)if(k%d==0)v+=d*((k/d)%2==0?even[d][pos]:odd[d][pos]);
                        b[k]=v;
                        for(int i=1;i<k;i++)v+=a[i]*b[k-i];
                        if(v%k!=0)throw new Exception("Newton");
                        a[k]=-v/k;
                    }
                    for(int i=0;i<h;i++)a[2*h-i]=q[h-i]*a[i];
                    for(int k=h+1;k<=top;k++){
                        long v=k<=2*h?k*a[k]:0;
                        for(int i=1;i<k && i<=2*h;i++)v+=a[i]*b[k-i];
                        b[k]=-v;
                    }
                    partial[t,0]++;
                    for(int k=1;k<=top;k++)partial[t,k]+=b[k]*(k%2==0?1:sgn);
                }
            }
        });
        foreach(int delta in row.Select(v=>Math.Abs(v[3])).Distinct()){
            var sums=new Int128[top+1];
            for(int i=0;i<row.Length;i++){
                if(Math.Abs(row[i][3])!=delta)continue;
                for(int k=0;k<=top;k++)sums[k]+=row[i][2]*partial[i,k];
            }
            for(int k=1;k<=top;k++){
                if(delta==0 && k%2!=0)sums[k]=0;
                if(Math.Abs((double)sums[k])>2*h*Math.Pow(5,k/2.0)*(double)sums[0]+1)throw new Exception("Weil");
            }
            sw.WriteLine($"{f},{R},{delta},"+String.Join(",",sums));
        }
        sw.Flush();Log($"   {f}/{R} complete {watch.Elapsed}");
    }
    public static void Compute(string csv,string output,int jobs,int minF,int maxF,int onlyR=-1,int start=0,int limit=10000){
        var rows=File.ReadAllLines(csv).Skip(1).Select(x=>x.Split(',').Select(int.Parse).ToArray());
        using var sw=new StreamWriter(output);
        sw.WriteLine("f,R,abs,count,"+String.Join(",",Enumerable.Range(1,29).Select(k=>"b"+k)));
        foreach(var set in rows.Where(x=>x[0]>=minF&&x[0]<=maxF&&(onlyR==-1||onlyR==x[1])).GroupBy(x=>x[0]*10+x[1])){
            var r=set.Skip(start).Take(limit).ToArray();
            if(r.Length==0)continue;
            new Kernels(r,jobs).Run(sw);
            GC.Collect();
        }
    }
}
