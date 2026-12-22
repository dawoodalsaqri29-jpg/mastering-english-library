// 1D Lagrangian viscous thread / drop simulator (own code).
// Fluid column = stack of constant-volume slices between nodes. Forces:
// surface tension (gradient of discrete surface area), gravity, and
// extensional (Trouton, 3*mu) viscosity solved implicitly. Handles a pendant
// drop growing at a nozzle, the falling bulb + trailing thread, a steady
// stream, pinch-off into separate pieces and the pour running dry.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
static const double PI=3.14159265358979;
static const double G=981.0, SIG=53.0 /*gamma/rho cm3/s2*/;
static double NU=5.0; // cm2/s
static const double R0=0.30, LLAND=7.5;
struct Piece{ vector<double> z,v,V; bool top; bool landed; };
static inline double fr(double z1,double a1,double z2,double a2){ return PI*(a1+a2)*sqrt((z2-z1)*(z2-z1)+(a2-a1)*(a2-a1)); }
// area of the frusta touching segments s0..s1
static double areaWin(const Piece&p,int s0,int s1){
  int ns=p.V.size(); s0=max(s0,0); s1=min(s1,ns-1);
  auto A=[&](int i){ return sqrt(p.V[i]/(PI*(p.z[i+1]-p.z[i]))); };
  auto C=[&](int i){ return 0.5*(p.z[i]+p.z[i+1]); };
  double a=0;
  for(int i=s0;i<s1;i++) a+=fr(C(i),A(i),C(i+1),A(i+1));
  if(s0==0){ if(p.top) a+=fr(p.z[0],R0,C(0),A(0)); else a+=fr(p.z[0],0,C(0),A(0)); }
  if(s1==ns-1 && !p.landed) a+=fr(C(ns-1),A(ns-1),p.z[ns],0);
  return a;
}
static double Qin(double t){
  // slow feed: a drop swells; then the pour opens up; then it runs dry
  auto ss=[](double a,double b,double x){ x=(x-a)/(b-a); x=x<0?0:x>1?1:x; return x*x*(3-2*x); };
  double q=0.035+0.03*ss(0,2.5,t);
  q+=5.5*ss(2.3,3.6,t);
  q*=1.0-0.66*ss(5.0,6.6,t); q*=1.0-ss(9.6,11.2,t);
  return q;
}
int main(int argc,char**argv){
  double T=17.0, dt=1.5e-5, dtOut=1.0/2000;
  if(argc>1) NU=atof(argv[1]);
  vector<Piece> ps; Piece p0; p0.top=true; p0.landed=false;
  int n0=6; for(int i=0;i<=n0;i++){ p0.z.push_back(0.02*i); p0.v.push_back(0);} 
  for(int i=0;i<n0;i++) p0.V.push_back(PI*R0*R0*0.02*(1.0-0.9*(i+0.5)/n0*(i+0.5)/n0));
  ps.push_back(p0);
  FILE*f=fopen("out/jet.bin","wb");
  int nOut=(int)(T/dtOut)+1; float hdr[4]={(float)nOut,(float)dtOut,(float)LLAND,(float)R0}; fwrite(hdr,4,4,f);
  double t=0, qAcc=0; int outI=0; long step=0; double firstLand=-1;
  vector<double> F,a,b,c,d;
  while(outI<nOut){
    if(t>=outI*dtOut){
      int np=ps.size(); fwrite(&np,4,1,f);
      float aL=0;
      for(auto&p:ps){
        int n=p.z.size(), ns=n-1; int fl=(p.top?1:0)|(p.landed?2:0); fwrite(&n,4,1,f); fwrite(&fl,4,1,f);
        vector<float> zz(n),rr(n);
        for(int j=0;j<n;j++){ zz[j]=p.z[j];
          double r; auto A=[&](int i){ return sqrt(p.V[i]/(PI*(p.z[i+1]-p.z[i]))); };
          if(j==0) r=p.top?R0:0; else if(j==ns) r=p.landed?A(ns-1):0; else r=0.5*(A(j-1)+A(j));
          rr[j]=r; if(j>0&&p.z[j-1]<LLAND&&p.z[j]>=LLAND) aL=r; }
        fwrite(zz.data(),4,n,f); fwrite(rr.data(),4,n,f);
      }
      float q[2]={(float)(qAcc/dtOut),aL}; fwrite(q,4,2,f); qAcc=0; outI++;
      if(outI%2000==0){ double vol=0; int nn=0; for(auto&p:ps){ for(double x:p.V) vol+=x; nn+=p.z.size(); }
        fprintf(stderr,"t=%.2f pieces=%d nodes=%d vol=%.3f tip=%.2f Qin=%.2f Qout=%.2f\n",t,(int)ps.size(),nn,vol,ps[0].z.back(),Qin(t),q[0]); }
    }
    double Q=Qin(t);
    for(size_t pi=0;pi<ps.size();pi++){ Piece&p=ps[pi];
      int ns=p.V.size(), n=ns+1;
      F.assign(n,0);
      for(int j=0;j<n;j++){
        if(j==0&&p.top) continue;
        double m=0.5*((j>0?p.V[j-1]:0)+(j<ns?p.V[j]:0));
        double eps=1e-6, z0=p.z[j];
        p.z[j]=z0+eps; double Ap=areaWin(p,j-2,j+1);
        p.z[j]=z0-eps; double Am=areaWin(p,j-2,j+1); p.z[j]=z0;
        F[j]=-SIG*(Ap-Am)/(2*eps)+m*G;
      }
      // implicit viscous solve
      a.assign(n,0); b.assign(n,0); c.assign(n,0); d.assign(n,0);
      double vin=Q/(PI*R0*R0);
      for(int j=0;j<n;j++){
        if(j==0&&p.top){ b[j]=1; d[j]=vin; continue; }
        double m=0.5*((j>0?p.V[j-1]:0)+(j<ns?p.V[j]:0));
        double km=0,kp=0;
        if(j>0){ double l=p.z[j]-p.z[j-1]; km=3*NU*p.V[j-1]/(l*l); }
        if(j<ns){ double l=p.z[j+1]-p.z[j]; kp=3*NU*p.V[j]/(l*l); }
        a[j]=-km; c[j]=-kp; b[j]=m/dt+km+kp; d[j]=m*p.v[j]/dt+F[j];
      }
      for(int j=1;j<n;j++){ double w=a[j]/b[j-1]; b[j]-=w*c[j-1]; d[j]-=w*d[j-1]; }
      p.v[n-1]=d[n-1]/b[n-1]; for(int j=n-2;j>=0;j--) p.v[j]=(d[j]-c[j]*p.v[j+1])/b[j];
      for(int j=0;j<n;j++){ if(j==0&&p.top) continue; 
        // flux through the landing plane
        p.z[j]+=dt*p.v[j]; }
      if(p.top){ p.V[0]+=Q*dt; }
      // keep ordering sane
      for(int j=1;j<n;j++) if(p.z[j]<p.z[j-1]+1e-4) p.z[j]=p.z[j-1]+1e-4;
      // landing / outflow
      if(!p.landed && p.z[n-1]>LLAND){ p.landed=true; if(firstLand<0){ firstLand=t; fprintf(stderr,"first landing t=%.4f\n",t);} }
      if(p.landed){
        // flux through plane = pi a^2 v at straddling segment
        for(int i=0;i<ns;i++) if(p.z[i]<LLAND&&p.z[i+1]>=LLAND){ double l=p.z[i+1]-p.z[i]; qAcc+=p.V[i]/l*0.5*(p.v[i]+p.v[i+1])*dt; break; }
        while(p.V.size()>2 && p.z[p.z.size()-2]>LLAND+0.25){ p.z.pop_back(); p.v.pop_back(); p.V.pop_back(); }
        if(p.z[0]>LLAND){ ps.erase(ps.begin()+pi); pi--; continue; }
      }
      // remesh
      ns=p.V.size();
      for(int i=0;i<ns;i++){ double l=p.z[i+1]-p.z[i];
        double rad=sqrt(p.V[i]/(PI*l)); double lmax=rad>0.12?0.045:0.07;
        if(l>lmax){ double zm=0.5*(p.z[i]+p.z[i+1]), vm=0.5*(p.v[i]+p.v[i+1]);
          p.z.insert(p.z.begin()+i+1,zm); p.v.insert(p.v.begin()+i+1,vm); double h=p.V[i]*0.5; p.V[i]=h; p.V.insert(p.V.begin()+i+1,h); ns++; i++; }
        else if(l<0.012 && ns>3 && i>0 && i<ns-1){ // merge with next
          p.V[i]+=p.V[i+1]; p.V.erase(p.V.begin()+i+1); p.z.erase(p.z.begin()+i+1); p.v.erase(p.v.begin()+i+1); ns--; }
      }
      // pinch-off
      ns=p.V.size(); int cut=-1; double amin=1e9;
      for(int i=1;i<ns-1;i++){ double r=sqrt(p.V[i]/(PI*(p.z[i+1]-p.z[i]))); if(r<amin){amin=r;cut=i;} }
      if(cut>0 && amin<0.006){
        Piece q; q.top=false; q.landed=p.landed;
        q.z.assign(p.z.begin()+cut+1,p.z.end()); q.v.assign(p.v.begin()+cut+1,p.v.end()); q.V.assign(p.V.begin()+cut+1,p.V.end());
        p.z.resize(cut+1); p.v.resize(cut+1); p.V.resize(cut); p.landed=false;
        double vq=0; for(double x:q.V) vq+=x; double vp=0; for(double x:p.V) vp+=x;
        bool keepQ = q.V.size()>=2 && vq>2e-5, keepP = p.V.size()>=2 && (p.top||vp>2e-5);
        if(!keepP){ if(p.top){ /* never drop the nozzle piece */ while(p.V.size()<2){ p.z.push_back(p.z.back()+0.01); p.v.push_back(0); p.V.push_back(1e-6);} } else { ps.erase(ps.begin()+pi); pi--; } }
        if(keepQ) ps.push_back(q);
      }
    }
    t+=dt; step++;
  }
  fclose(f); fprintf(stderr,"done steps=%ld firstLand=%.4f\n",step,firstLand);
}
