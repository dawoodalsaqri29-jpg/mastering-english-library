// Thin-film (lubrication) simulator for the syrup on the stack (own code).
// h_t = -div( -M(h) grad P ),  P = g*Z + g*nz*h - sigma*lap(h) - Pi(h)
// solved on the "unrolled" surface of the stack: polar arc-length coordinates
// (s,theta) laid out on a Cartesian grid. Z is the true height of the solid
// under each cell (ray-cast from the scene geometry), so the film runs over the
// butter, round the berries, off the pancake edge, down the side and onto the plate.
#include "scene.h"
#include <cstdio>
#include <vector>
#include <cstdint>
#include <omp.h>
using namespace std;
static const int N=352; static const float DX=0.1f, HALF=N*DX*0.5f;
static const double G=981, SIG=53, HS_=0.02; // precursor thickness
int main(int argc,char**argv){
  double NU=argc>1?atof(argv[1]):7.0; double Tend=argc>2?atof(argv[2]):18.5;
  double THETA_E=0.95; double KD=SIG*(1-cos(THETA_E))*2.0/HS_;
  // --- load jet outflow ---
  FILE*fj=fopen("out/jet.bin","rb"); float hdr[4]; if(fread(hdr,4,4,fj)!=4) return 1; int nOut=(int)hdr[0]; double dtJ=hdr[1];
  vector<float> Qj(nOut),Aj(nOut);
  for(int k=0;k<nOut;k++){ int np; if(fread(&np,4,1,fj)!=1) return 1; for(int i=0;i<np;i++){ int n,fl; if(fread(&n,4,1,fj)!=1||fread(&fl,4,1,fj)!=1) return 1; fseek(fj,8L*n,SEEK_CUR);} float q[2]; if(fread(q,4,2,fj)!=2) return 1; Qj[k]=q[0]; Aj[k]=q[1]; }
  fclose(fj);
  // --- substrate maps ---
  int NN=N*N; vector<float> Z(NN),NZ(NN),CM(NN),J(NN);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<N;j++) for(int i=0;i<N;i++){
    float u=(i+0.5f)*DX-HALF, v=(j+0.5f)*DX-HALF; float s=sqrtf(u*u+v*v); float cs=s>1e-5f?u/s:1, sn=s>1e-5f?v/s:0;
    float r,z,nr,nz; profPoint(s,r,z,nr,nz); vec3 p0(r*cs,r*sn,z), n0(nr*cs,nr*sn,nz);
    vec3 o=p0+n0*1.6f; float t=0; bool hit=false;
    for(int k=0;k<400&&t<6;k++){ float d=sdSubstrate(o-n0*t); if(d<0.002f){hit=true;break;} t+=d*0.8f; }
    vec3 q=o-n0*t; float e=0.01f;
    vec3 g(sdSubstrate(q+vec3(e,0,0))-sdSubstrate(q-vec3(e,0,0)),sdSubstrate(q+vec3(0,e,0))-sdSubstrate(q-vec3(0,e,0)),sdSubstrate(q+vec3(0,0,e))-sdSubstrate(q-vec3(0,0,e)));
    g=normalize(g); if(!hit){ q=p0; g=n0; }
    int id=j*N+i; float zz=q.z;
    if(s<S1+0.3f){ zz+=0.012f*v+0.03f*(fbm(vec3(u*1.3f,v*1.3f,5.5f),3)-0.5f); // slight lean toward camera + waviness
      float th=atan2f(v,u); float nt=0.5f+0.5f*sinf(8*th+0.3f)+0.3f*sinf(13*th+2.2f)+0.2f*sinf(5*th+0.4f); // raised rim with low notches -> separate drips
      float e=(s-(S1-0.35f))/0.32f; zz+=0.23f*sstep(0.15f,0.5f,nt)*expf(-e*e); }
    bool flat=(s<S1||s>S4); Z[id]=zz; NZ[id]=flat?1.0f:clampf(g.z,0.03f,1.0f); float c=dot(g,n0); CM[id]=(flat?1.0f:0.4f)*clampf(c*c,flat?0.35f:0.55f,1.0f)*(0.6f+0.8f*vnoise(vec3(u*2.5f,v*2.5f,9.1f)));
    J[id]=clampf(s>0.5f?r/s:1.0f,0.2f,1.0f);
  }
  vector<float> h(NN,(float)HS_),hn(NN),P(NN),FX((N+1)*N),FY((N+1)*N);
  FILE*fo=fopen("out/film.bin","wb"); double dtOut=1.0/60; int nFrames=(int)(Tend/dtOut)+1;
  float fh[4]={(float)N,DX,(float)nFrames,(float)dtOut}; fwrite(fh,4,4,fo);
  vector<uint16_t> q16(NN);
  double t=0; int outI=0; long steps=0; int ci=(int)((LAND_X+HALF)/DX), cj=(int)((LAND_Y+HALF)/DX);
  int bx0=ci-8,bx1=ci+8,by0=cj-8,by1=cj+8; double tWall=omp_get_wtime();
  while(outI<nFrames){
    if(t>=outI*dtOut){
      for(int k=0;k<NN;k++) q16[k]=(uint16_t)clampf(h[k]*20000.0f,0,65535);
      fwrite(q16.data(),2,NN,fo); outI++;
      if(outI%60==0){ double vol=0; float hm=0; for(int k=0;k<NN;k++){ if(h[k]>HS_*1.5f) vol+=h[k]*J[k]*DX*DX; hm=max(hm,h[k]); }
        fprintf(stderr,"t=%.2f vol=%.1f hmax=%.3f box=[%d,%d]x[%d,%d] steps=%ld wall=%.0fs\n",t,vol,hm,bx0,bx1,by0,by1,steps,omp_get_wtime()-tWall); }
    }
    int jk=min((int)(t/dtJ),nOut-1); double Q=Qj[jk];
    if(Q<=0){ // nothing arriving: if film is still empty just skip ahead
      bool empty=(bx1-bx0<=16); if(empty){ t+=dtOut*0.25; continue; } }
    float hm=0;
    #pragma omp parallel for reduction(max:hm)
    for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1;i++) hm=max(hm,h[j*N+i]);
    double hc=min((double)hm,1.2), hcap=min(hc,0.42);
    double dt=min(min(0.022*pow(DX,4)*3*NU/(SIG*hcap*hcap*hcap), 0.15*DX*DX*3*NU/(G*hc*hc*hc)), 0.2*DX*NU/(G*2.0*hc*hc));
    dt=min(dt,2e-4);
    float sg=max(0.26f,Aj[jk]*1.6f); float qn=(float)(Q/(2*PI_F*sg*sg));
    #pragma omp parallel
    {
    #pragma omp for
    for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1;i++){ int id=j*N+i; float hh=h[id];
      float lap=(h[id-1]+h[id+1]+h[id-N]+h[id+N]-4*hh)/(DX*DX); float e=(float)HS_/hh;
      P[id]=(float)(-SIG*lap-KD*(e*e*e-e*e)); }
    #pragma omp for
    for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1+1;i++){ int R=j*N+i,L=R-1; 
      float cf=0.5f*(CM[L]+CM[R]), hfu=min(0.5f*(h[L]+h[R]),1.2f), hf=min(hfu,0.42f); float Mp=cf*hf*hf*hf; float Mh=cf*hfu*hfu*hfu; float hy=(float)G*(NZ[R]*h[R]-NZ[L]*h[L])/DX;
      float gz=(float)G*clampf(Z[R]-Z[L],-2.5f*DX,2.5f*DX)/DX; float hu=min(gz<0?h[L]:h[R],1.2f); float Mg=cf*hu*hu*hu;
      float pg=(i==bx0||i==bx1+1)?0:(P[R]-P[L])/DX;
      FX[j*(N+1)+i]=-(Mp*pg+Mh*hy+Mg*gz)*0.5f*(J[L]+J[R])/(float)(3*NU); }
    #pragma omp for
    for(int j=by0;j<=by1+1;j++) for(int i=bx0;i<=bx1;i++){ int R=j*N+i,L=R-N;
      float cf=0.5f*(CM[L]+CM[R]), hfu=min(0.5f*(h[L]+h[R]),1.2f), hf=min(hfu,0.42f); float Mp=cf*hf*hf*hf; float Mh=cf*hfu*hfu*hfu; float hy=(float)G*(NZ[R]*h[R]-NZ[L]*h[L])/DX;
      float gz=(float)G*clampf(Z[R]-Z[L],-2.5f*DX,2.5f*DX)/DX; float hu=min(gz<0?h[L]:h[R],1.2f); float Mg=cf*hu*hu*hu;
      float pg=(j==by0||j==by1+1)?0:(P[R]-P[L])/DX;
      FY[i*(N+1)+j]=-(Mp*pg+Mh*hy+Mg*gz)*0.5f*(J[L]+J[R])/(float)(3*NU); }
    #pragma omp for
    for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1;i++){ int id=j*N+i;
      float div=(FX[j*(N+1)+i+1]-FX[j*(N+1)+i]+FY[i*(N+1)+j+1]-FY[i*(N+1)+j])/DX;
      float u=(i+0.5f)*DX-HALF-LAND_X, v=(j+0.5f)*DX-HALF-LAND_Y; float src=qn*expf(-(u*u+v*v)/(2*sg*sg));
      hn[id]=max(h[id]+(float)dt*(-div/J[id]+src),(float)HS_*0.3f); }
    #pragma omp for
    for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1;i++) h[j*N+i]=hn[j*N+i];
    }
    t+=dt; steps++;
    if(steps%200==0){ // grow active box
      int a0=N,a1=0,b0=N,b1=0;
      for(int j=by0;j<=by1;j++) for(int i=bx0;i<=bx1;i++) if(h[j*N+i]>HS_*1.15f){ a0=min(a0,i);a1=max(a1,i);b0=min(b0,j);b1=max(b1,j);} 
      if(a1>=a0){ bx0=max(2,min(bx0,a0-8)); bx1=min(N-3,max(bx1,a1+8)); by0=max(2,min(by0,b0-8)); by1=min(N-3,max(by1,b1+8)); }
    }
  }
  fclose(fo); fprintf(stderr,"film done steps=%ld\n",steps);
}
