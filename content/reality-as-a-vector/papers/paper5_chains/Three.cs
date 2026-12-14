using System;
using System.Collections.Generic;

// Exact arithmetic in F_101. Site 1 is the low bit. There are no solver dependencies.
public class ThreeDixon {
 const int P=101;
 static int M(int a){ int b=a%P;return b<0?b+P:b; }
 static int Inv(int x){for(int i=1;i<P;i++)if(M(i*x)==1)return i;throw new Exception("Not a unit");}
 static int Sign(int i,int mask) {
    i &= mask; return ((i^(i>>1)^(i>>2))&1)==0 ? 1 : -1;
 }
 static int[] Hamiltonian(bool complex) {
    int[] c={113,73,32,33,176,147,211,64,46,149};
    int[] ops={1,2,4,3,6};
    int[] h=new int[64];
    for(int i=0;i<8;i++) {
       for(int j=0;j<5;j++){
           h[i*8+(i^ops[j])] += c[j];
           h[i*8+i] += c[j+5]*Sign(i,ops[j]);
       }
       if(complex) h[i*8+(i^1)] += 13*Sign(i,1); // 13 i Y on site 1
    }
    return Array.ConvertAll(h,M);
 }
 static int[] Power(int[] h,int[] a) {
    int[] b=new int[64];
    for(int i=0;i<8;i++)for(int j=0;j<8;j++){
      int t=0;for(int k=0;k<8;k++)t+=h[8*i+k]*a[8*k+j];b[8*i+j]=M(t);
    }
    return b;
 }
 static int[] Monomials(int[] x){
    int[] u=new int[64];u[0]=1;
    for(int j=0;j<6;j++) for(int k=0;k<(1<<j);k++) u[k+(1<<j)]=M(u[k]*x[j]);
    return u;
 }
 static int Dot(int[] a,int[] b){int t=0;for(int k=0;k<a.Length;k++) t+=a[k]*b[k];return M(t);}
 static int[][] Equations(bool complex,int[] mark) {
    int[] h=Hamiltonian(complex), id=new int[64];
    for(int j=0;j<8;j++)id[9*j]=1;
    int[][] powers=new int[15][];powers[0]=id;
    for(int j=1;j<15;j++)powers[j]=Power(h,powers[j-1]);
    int[][] gram=new int[8][];
    for(int j=0;j<8;j++){
        gram[j]=new int[8];
        for(int k=0;k<8;k++)gram[j][k]=Dot(id,powers[k+j]);
    }
    if(Rank(gram)!=8)throw new Exception("Repeated eigenvalue");
    int[] u=Monomials(mark);
    int a=Dot(u,id);
    if(a==0)throw new Exception("Vanishing overlap");
    int[][] eq=new int[7][];
    for(int j=0;j<7;j++){
       int b=Dot(u,powers[j+1]);eq[j]=new int[64];
       for(int k=0;k<64;k++) eq[j][k]=M(a*powers[j+1][k]-b*id[k]);
    }
    return eq;
 }
 static int[] Values(int[][] eq,int[] x){
    int[] u=Monomials(x),v=new int[7];
    for(int i=0;i<7;i++)v[i]=Dot(u,eq[i]);return v;
 }
 static int Jacobian(int[][] eq,int[] mark) {
    foreach(int v in Values(eq,mark))if(v!=0)throw new Exception("Missing section");
    int[][] jac=new int[6][];
    for(int i=0;i<6;i++){mark[i]++;jac[i]=Values(eq,mark);mark[i]--;}
    return Rank(jac);
 }
 static int Rank(int[][] a){
    int p=0;
    for(int j=0;j<a[0].Length && p<a.Length;j++){
       int k=p;
       while(k<a.Length && a[k][j]==0) k++;
       if(k==a.Length)continue;
       int[] row=a[k];a[k]=a[p];a[p]=row;
       int iv=Inv(row[j]);
       for(k=p+1;k<a.Length;k++){
         int[] v=a[k];int c=M(v[j]*iv);
         if(c!=0)for(int h=j+1;h<v.Length;h++)v[h]=M(v[h]-c*row[h]);
       }
       p++;
    }
    return p;
 }
 static int Det(int[] a){
    int d=1;
    for(int j=0;j<7;j++){
       int k=j;while(k<7 && a[k*7+j]==0)k++;
       if(k==7)return 0;
       if(k!=j){
         d=-d;
         for(int l=j;l<7;l++){int t=a[7*k+l];a[7*k+l]=a[7*j+l];a[7*j+l]=t;}
       }
       int u=a[8*j];d=M(d*u);int iv=Inv(u);
       for(k=j+1;k<7;k++){
         int c=M(a[k*7+j]*iv);
         for(int l=j+1;l<7;l++)a[7*k+l]=M(a[7*k+l]-c*a[7*j+l]);
       }
    }
    return d;
 }
 static int[][] Grid(bool dual){
    int[][] points=new int[720][];
    for(int j=0;j<720;j++){
       points[j]=new int[6];int v=j;
       for(int k=0;k<6;k++){
         int count=dual?6-k:k+1;
         points[j][k]=(dual?8:0)+v%count;v/=count;
       }
    }
    return points;
 }
 static int[][] Bezout(int[][] eq) {
    int[][] x=Grid(false),y=Grid(true),matrix=new int[720][];
    var cache=new Dictionary<int,int[]>();
    int[] pt=new int[6],a=new int[49];
    for(int i=0;i<720;i++){
       matrix[i]=new int[720];
       for(int j=0;j<720;j++){
         int divisor=1;
         for(int r=0;r<=6;r++){
           int key=0;
           for(int l=0;l<6;l++){
             pt[l]=l<r ? y[j][l] : x[i][l];
             key=key*16+pt[l];
           }
           int[] row;
           if(!cache.TryGetValue(key,out row)){
               row=Values(eq,pt);cache.Add(key,row);
           }
           Array.Copy(row,0,a,7*r,7);
           if(r<6) divisor=M(divisor*(y[j][r]-x[i][r]));
         }
         matrix[i][j]=M(Det(a)*Inv(divisor));
       }
    }
    return matrix;
 }
 public static string Test(bool complex){
    int[] mark={1,2,3,4,5,6},swap={4,5,6,1,2,3};
    int[][] eq=Equations(complex,mark);
    int jac=Jacobian(eq,mark),other=complex?0:Jacobian(eq,swap);
    int r=Rank(Bezout(eq));
    return (complex?"complex":"real")+" Jacobian "+jac+(complex?"":" swap "+other)+" Dixon rank "+r;
 }
}
