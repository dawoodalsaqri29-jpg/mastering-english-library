// Own light renderer: sphere-traced SDF scene, Whitted-style reflection/refraction with
// Beer-Lambert absorption for the syrup, soft shadows, AO, analytic bokeh environment,
// depth-of-field (scatter-as-gather), bloom, filmic tone map. Writes PPM frames.
#include "scene.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <cstdint>
#include <string>
#include <omp.h>
using namespace std;
enum{MAT_TABLE,MAT_PLATE,MAT_PANCAKE,MAT_BUTTER,MAT_BERRY,MAT_SPOUT};
static const float JET_L=7.5f, ZS=LAND_Z+JET_L, JR0=0.30f, H0=0.035f;
static const vec3 SIGA(0.46f,1.5f,4.0f);
static const float IOR=1.45f;
// ---------------- simulation data ----------------
static int FN=0; static float FDX=0.1f; static int FNF=0; static float FDT=1; static FILE* gFilm=nullptr;
static const int UPS=4; static vector<float> HU; static int UN=0; static float UDX, UHALF;
static vector<unsigned char> jetBuf; static vector<size_t> jetOff; static float JDT=1;
static const int JM=4096; static float JA[JM+1], JD[JM+1], JG[JM+1]; static float JDZ=(JET_L+0.3f)/JM; static float JAMAX=0.4f;
static bool gShot1=false; static float gTipD=0;
static void loadSims(){
  gFilm=fopen("out/film.bin","rb"); float fh[4]; if(!gFilm||fread(fh,4,4,gFilm)!=4){fprintf(stderr,"no film\n"); exit(1);} FN=(int)fh[0]; FDX=fh[1]; FNF=(int)fh[2]; FDT=fh[3];
  UN=FN*UPS; UDX=FDX/UPS; UHALF=FN*FDX*0.5f; HU.assign((size_t)UN*UN,0);
  FILE*f=fopen("out/jet.bin","rb"); fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); jetBuf.resize(sz); if(fread(jetBuf.data(),1,sz,f)!=(size_t)sz) exit(1); fclose(f);
  float*h=(float*)jetBuf.data(); int nOut=(int)h[0]; JDT=h[1]; size_t o=16;
  for(int k=0;k<nOut;k++){ jetOff.push_back(o); int np=*(int*)&jetBuf[o]; o+=4; for(int i=0;i<np;i++){ int n=*(int*)&jetBuf[o]; o+=8+8*(size_t)n; } o+=8; }
}
static void setFilm(float tau){
  float fk=tau/FDT; int k=(int)fk; float w=fk-k; if(k>=FNF-1){k=FNF-2;w=1;} if(k<0){k=0;w=0;}
  vector<uint16_t> a((size_t)FN*FN),b((size_t)FN*FN);
  fseek(gFilm,16+(long)k*FN*FN*2,SEEK_SET); if(fread(a.data(),2,a.size(),gFilm)!=a.size()) memset(a.data(),0,a.size()*2);
  if(fread(b.data(),2,b.size(),gFilm)!=b.size()) b=a;
  vector<float> H((size_t)FN*FN); for(size_t i=0;i<H.size();i++) H[i]=(a[i]*(1-w)+b[i]*w)/20000.0f;
  // the simulator treats berries as hills; continue the surrounding pool level under them so the syrup meets the fruit cleanly
  { vector<float> H2=H; float half=FN*FDX*0.5f;
    auto smp=[&](float u,float v){ float x=(u+half)/FDX-0.5f,y=(v+half)/FDX-0.5f; int ix=min(max((int)x,0),FN-2),iy=min(max((int)y,0),FN-2); float fx=x-ix,fy=y-iy; return (H[(size_t)iy*FN+ix]*(1-fx)+H[(size_t)iy*FN+ix+1]*fx)*(1-fy)+(H[(size_t)(iy+1)*FN+ix]*(1-fx)+H[(size_t)(iy+1)*FN+ix+1]*fx)*fy; };
    for(int j=0;j<FN;j++) for(int i=0;i<FN;i++){ float u=(i+0.5f)*FDX-half, v=(j+0.5f)*FDX-half; float sv=sqrtf(u*u+v*v); bool top=sv<S1, plate=sv>S4; if(!top&&!plate) continue;
      float rw=top?sv:RP+RB+(sv-S4); float sc=sv>1e-4f?rw/sv:1; float wx=u*sc, wy=v*sc;
      for(int b=0;b<11;b++){ if((b<7)!=top) continue; float dx=wx-BERRY[b].x, dy=wy-BERRY[b].y; float d=sqrtf(dx*dx+dy*dy), R=BERRY[b].r+0.12f; if(d<R){ float px=BERRY[b].x+dx/(d+1e-5f)*(R+0.06f), py=BERRY[b].y+dy/(d+1e-5f)*(R+0.06f);
          float pr=sqrtf(px*px+py*py); float ps=top?pr:S4+pr-(RP+RB); float k=pr>1e-4f?ps/pr:1; H2[(size_t)j*FN+i]=max(H[(size_t)j*FN+i],smp(px*k,py*k)); } } }
    H.swap(H2); }
  { vector<float> B(H.size()); for(int j=0;j<FN;j++) for(int i=0;i<FN;i++){ float a=0; for(int b=-1;b<=1;b++) for(int c=-1;c<=1;c++){ int x=min(max(i+c,0),FN-1), y=min(max(j+b,0),FN-1); a+=H[(size_t)y*FN+x]*((b?1:2)*(c?1:2)); } B[(size_t)j*FN+i]=a/16.0f; } H.swap(B); }
  // cubic B-spline upsample
  #pragma omp parallel for
  for(int j=0;j<UN;j++) for(int i=0;i<UN;i++){
    float x=(i+0.5f)/UPS-0.5f, y=(j+0.5f)/UPS-0.5f; int ix=(int)floorf(x), iy=(int)floorf(y); float fx=x-ix, fy=y-iy;
    float wx[4]={(1-fx)*(1-fx)*(1-fx)/6,(3*fx*fx*fx-6*fx*fx+4)/6,(-3*fx*fx*fx+3*fx*fx+3*fx+1)/6,fx*fx*fx/6};
    float wy[4]={(1-fy)*(1-fy)*(1-fy)/6,(3*fy*fy*fy-6*fy*fy+4)/6,(-3*fy*fy*fy+3*fy*fy+3*fy+1)/6,fy*fy*fy/6};
    float s=0; for(int b2=0;b2<4;b2++){ int yy=min(max(iy-1+b2,0),FN-1); for(int a2=0;a2<4;a2++){ int xx=min(max(ix-1+a2,0),FN-1); s+=wx[a2]*wy[b2]*H[(size_t)yy*FN+xx]; } }
    HU[(size_t)j*UN+i]=s; }
}
static inline float filmH(float u,float v){
  float x=(u+UHALF)/UDX-0.5f, y=(v+UHALF)/UDX-0.5f; if(x<0||y<0||x>=UN-1||y>=UN-1) return 0;
  int ix=(int)x, iy=(int)y; float fx=x-ix, fy=y-iy; const float*p=&HU[(size_t)iy*UN+ix];
  return (p[0]*(1-fx)+p[1]*fx)*(1-fy)+(p[UN]*(1-fx)+p[UN+1]*fx)*fy;
}
static void setJet(float tau){
  int k=(int)(tau/JDT+0.5f); if(k<0)k=0; if(k>=(int)jetOff.size())k=jetOff.size()-1;
  for(int i=0;i<=JM;i++) JA[i]=0;
  size_t o=jetOff[k]; int np=*(int*)&jetBuf[o]; o+=4;
  for(int pi=0;pi<np;pi++){ int n=*(int*)&jetBuf[o]; int fl=*(int*)&jetBuf[o+4]; o+=8; float*z=(float*)&jetBuf[o]; float*r=(float*)&jetBuf[o+4*(size_t)n]; o+=8*(size_t)n;
    for(int j=0;j<n-1;j++){ float z0=z[j],z1=z[j+1],r0=r[j],r1=r[j+1]; int i0=max(0,(int)ceilf(z0/JDZ)), i1=min(JM,(int)floorf(z1/JDZ));
      for(int i=i0;i<=i1;i++){ float t=(i*JDZ-z0)/max(z1-z0,1e-6f); float a;
        if(j==n-2 && !(fl&2)) a=r0*sqrtf(max(0.0f,1-t*t));           // rounded free tip
        else if(j==0 && !(fl&1)) a=r1*sqrtf(max(0.0f,1-(1-t)*(1-t))); // rounded free top
        else a=r0+(r1-r0)*t;
        JA[i]=max(JA[i],a); } } }
  // light smoothing + derivative + gap distance
  static float tmp[JM+1]; for(int it=0;it<2;it++){ for(int i=1;i<JM;i++) tmp[i]=(JA[i-1]>0&&JA[i+1]>0&&JA[i]>0)?0.25f*JA[i-1]+0.5f*JA[i]+0.25f*JA[i+1]:JA[i]; for(int i=1;i<JM;i++) JA[i]=tmp[i]; }
  { float m=0; int mi=0; for(int i=(int)(0.35f/JDZ);i<=JM;i++) if(JA[i]>m){m=JA[i];mi=i;} gTipD=mi*JDZ; }
  JAMAX=0.05f; for(int i=0;i<=JM;i++) JAMAX=max(JAMAX,JA[i]);
  for(int i=0;i<=JM;i++) JD[i]=(JA[min(i+1,JM)]-JA[max(i-1,0)])/(2*JDZ);
  float g=1e9f; for(int i=0;i<=JM;i++){ if(JA[i]>0) g=0; else g+=JDZ; JG[i]=g; } g=1e9f; for(int i=JM;i>=0;i--){ if(JA[i]>0) g=0; else g+=JDZ; JG[i]=min(JG[i],g); }
}
static inline float sdJet(vec3 p){
  float dx=p.x-LAND_X, dy=p.y-LAND_Y; float rho=sqrtf(dx*dx+dy*dy); if(rho>1.2f) return rho-0.9f;
  float zeta=ZS-p.z; if(zeta<0) return sqrtf(max(rho-JR0,0.0f)*max(rho-JR0,0.0f)+zeta*zeta)+ (rho<JR0? 0:0);
  float x=zeta/JDZ; if(x>=JM) return sqrtf(rho*rho+(zeta-JM*JDZ)*(zeta-JM*JDZ))+0.02f;
  int i=(int)x; float f=x-i; float a=JA[i]*(1-f)+JA[i+1]*f;
  if(a<=0.0004f){ float g=JG[i]*(1-f)+JG[i+1]*f; float e=max(rho-JAMAX,0.0f); return max(sqrtf(e*e+g*g),0.012f); }
  float s=JD[i]*(1-f)+JD[i+1]*f; s=clampf(s,-5,5); return (rho-a)/sqrtf(1+s*s);
}
// ---------------- ceramic pouring lip (shot 1) ----------------
static const float SP_BE=0.60f, SP_GA=0.55f;
static const vec3 SP_E1=normalize(vec3(-cosf(SP_BE)*cosf(SP_GA),-cosf(SP_BE)*sinf(SP_GA),-sinf(SP_BE)));
static const vec3 SP_E2=normalize(cross(vec3(0,0,1),SP_E1)); static const vec3 SP_E3=cross(SP_E1,SP_E2);
static const vec3 SP_RAD(4.2f,1.55f,1.5f);
static const vec3 LIP(LAND_X,LAND_Y,ZS+0.05f);
static const vec3 SP_C=LIP-SP_E1*(SP_RAD.x+0.02f)+SP_E3*0.06f;
static inline float sdEll(vec3 q,vec3 r){ float k0=length(vec3(q.x/r.x,q.y/r.y,q.z/r.z)); float k1=length(vec3(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z))); return k0*(k0-1.0f)/(k1+1e-9f); }
static inline float sdSpout(vec3 p){
  vec3 d=p-SP_C; vec3 q(dot(d,SP_E1),dot(d,SP_E2),dot(d,SP_E3));
  if(dot(q,q)>36.0f) return length(q)-5.0f;
  float sh=fabsf(sdEll(q,SP_RAD))-0.10f; float cut=q.z-0.0f;
  float a=sh,b=cut; float ox=max(a+0.09f,0.0f),oy=max(b+0.09f,0.0f); return (sqrtf(ox*ox+oy*oy)+min(max(a,b)+0.09f,0.0f)-0.09f)*0.85f;
}
static inline float sdTongue(vec3 p){
  vec3 d=p-SP_C; vec3 q(dot(d,SP_E1),dot(d,SP_E2),dot(d,SP_E3));
  if(dot(q,q)>36.0f) return length(q)-5.0f;
  float in=sdEll(q,SP_RAD-vec3(0.10f)); float lvl=p.z-(LIP.z+0.42f)+0.06f*sinf(p.x*2.0f)*0.0f;
  float a=in,b=lvl; float ox=max(a+0.12f,0.0f),oy=max(b+0.12f,0.0f); float pool=(sqrtf(ox*ox+oy*oy)+min(max(a,b)+0.12f,0.0f)-0.12f)*0.85f;
  vec3 e=p-(LIP+vec3(0,0,0.10f)); float bead=length(e)-0.30f;
  return smin(pool,bead,0.25f);
}
static inline float sdTable(vec3 p){ float dx=fabsf(p.x)-70, dy=max(p.y-21.0f,-p.y-80.0f), dz=fabsf(p.z+1.5f)-1.5f; float ox=max(dx,0.0f),oy=max(dy,0.0f),oz=max(dz,0.0f); return sqrtf(ox*ox+oy*oy+oz*oz)+min(max(dx,max(dy,dz)),0.0f)-0.15f*0+0.0f; }
// ---------------- scene evaluation ----------------
static int gDbgMode=0;
static thread_local bool gExact=false;
struct Ev{ float dO,dS; int mat; };
static inline Ev eval(vec3 p,bool wantS=true){
  Ev e;
  if(gShot1){ e.dO=sdSpout(p); e.mat=MAT_SPOUT; e.dS=wantS?smin(sdJet(p),sdTongue(p),0.22f):1e9f; return e; }
  e.dO=sdTable(p); e.mat=MAT_TABLE; float dJ=wantS?sdJet(p):1e9f;
  float r2=p.x*p.x+p.y*p.y;
  if(!gExact&&(r2>15.6f*15.6f||p.z>ZTOP+3.0f)){ float bd=max(sqrtf(r2)-15.3f,p.z-(ZTOP+2.8f)); e.dO=min(e.dO,max(bd,0.1f)); e.dS=dJ; return e; }
  float r=sqrtf(r2);
  float dPl=sdPlate(p); if(dPl<e.dO){e.dO=dPl;e.mat=MAT_PLATE;}
  float dBe=sdBerries(p); if(dBe<e.dO){e.dO=dBe;e.mat=MAT_BERRY;}
  float dBu=1e9f, dSt=1e9f; float di[NPC]; bool nearStack=false;
  { vec3 bq=p-BUT_C; float bl=length(bq); if(bl>3.6f&&!gExact) dBu=bl-2.2f; else dBu=sdButter(p); if(dBu<e.dO){e.dO=dBu;e.mat=MAT_BUTTER;}
    float bd=max(r-6.6f,max(p.z-(ZTOP+0.15f),ZPL-0.2f-p.z));
    if(bd>(wantS?1.8f:0.7f)&&!gExact) dSt=bd-0.3f; else { nearStack=true; for(int i=0;i<NPC;i++){ di[i]=sdPancake(p,i); dSt=min(dSt,di[i]); } }
    if(dSt<e.dO){e.dO=dSt;e.mat=MAT_PANCAKE;}
  }
  // syrup film
  float dF=1e9f;
  if(wantS && r<12.2f && p.z<ZTOP+2.0f){
    float base0=min(min(dSt,dPl),dBu);
    if(base0>1.35f) dF=base0-1.3f;
    else{
      float s=profS(r,p.z); float sc=r>1e-4f?s/r:1.0f; float h=filmH(p.x*sc,p.y*sc);
      float wk=sstep(0.03f,0.15f,h); float k=0.02f+0.28f*wk;
      float st=dSt; if(nearStack){ st=1e9f; for(int i=0;i<NPC;i++) st=smin(st,di[i],k); }
      float sideW=sstep(S1-0.3f,S1+0.5f,s)*sstep(S4+0.6f,S4-0.1f,s), plW=sstep(S4-0.1f,S4+0.6f,s); float hd=sstep(0.03f,0.08f,h)*(h*(1.0f+1.4f*sideW+0.7f*plW)+0.03f*sideW);
      float base=smin(st,dPl,0.02f+0.23f*wk); float dB2=dBu; if(dBu<hd+0.8f) dB2=sdButter(p-vec3(0,0,hd))+hd; base=smin(base,dB2,0.02f+0.10f*wk);
      dF=base-hd+0.004f;
    }
  }
  e.dS=smin(dF,dJ,0.22f); return e;
}
static inline vec3 nrmO(vec3 p){ const float h=0.004f; return normalize(vec3(1,-1,-1)*eval(p+vec3(h,-h,-h),false).dO+vec3(-1,-1,1)*eval(p+vec3(-h,-h,h),false).dO+vec3(-1,1,-1)*eval(p+vec3(-h,h,-h),false).dO+vec3(1,1,1)*eval(p+vec3(h,h,h),false).dO); }
static inline vec3 nrmS(vec3 p){ const float h=0.03f; return normalize(vec3(1,-1,-1)*eval(p+vec3(h,-h,-h)).dS+vec3(-1,-1,1)*eval(p+vec3(-h,-h,h)).dS+vec3(-1,1,-1)*eval(p+vec3(-h,h,-h)).dS+vec3(1,1,1)*eval(p+vec3(h,h,h)).dS); }
// ---------------- environment ----------------
static const vec3 LKEY=normalize(vec3(-0.45f,0.80f,0.50f)); static const vec3 KEYCOL(2.7f,2.05f,1.35f);
static const vec3 LFILL=normalize(vec3(0.55f,-0.65f,0.5f)); static const vec3 FILLCOL(0.11f,0.14f,0.20f);
struct Disc{ vec3 d; float cr; vec3 col; }; static vector<Disc> discs; static float gBokehScale=1;
static void initEnv(){ unsigned s=1234567; auto rnd=[&](){ s=s*1664525u+1013904223u; return ((s>>8)&0xffff)/65535.0f; };
  for(int i=0;i<250;i++){ float az=(rnd()-0.5f)*2.3f, el=-0.33f+rnd()*0.69f; vec3 d(sinf(az)*cosf(el),cosf(az)*cosf(el),sinf(el));
    float rr0=rnd(); float rad=(0.016f+0.045f*rr0*rr0); float hue=rnd(); vec3 c=hue<0.55f?vec3(1.0f,0.50f,0.13f):hue<0.8f?vec3(1.0f,0.66f,0.26f):hue<0.95f?vec3(1.0f,0.33f,0.08f):vec3(1.0f,0.78f,0.45f);
    float I=0.035f+1.7f*rnd()*rnd()*rnd()*rnd(); discs.push_back({normalize(d),rad,c*I}); } }
static inline vec3 env(vec3 rd,bool sharp){
  float up=rd.z; vec3 c=mix(vec3(0.040f,0.022f,0.012f),vec3(0.010f,0.007f,0.006f),clampf(up*2.2f+0.15f,0,1));
  float g=dot(rd,normalize(vec3(-0.35f,1.0f,0.12f))); g=max(g,0.0f); c+=vec3(0.11f,0.045f,0.013f)*powf(g,sharp?45.0f:8.0f)*(sharp?1.0f:0.8f);
  // key softbox
  float a=dot(rd,LKEY); if(a>0.5f){ static const vec3 ux=normalize(cross(vec3(0,0,1),LKEY)), uy=cross(LKEY,ux); float u=dot(rd,ux)/a, v=dot(rd,uy)/a; float e=sharp?0.05f:0.25f;
    float m=sstep(0.42f+e,0.42f-e,fabsf(u))*sstep(0.24f+e,0.24f-e,fabsf(v)); c+=vec3(4.2f,3.2f,2.1f)*m*(sharp?1.0f:0.4f); }
  { static const vec3 fd=normalize(vec3(0.42f,-0.62f,0.66f)); float f=dot(rd,fd); if(f>0.6f){ static const vec3 fx=normalize(cross(vec3(0,0,1),fd)), fy=cross(fd,fx); float u=dot(rd,fx)/f, v=dot(rd,fy)/f; float e=sharp?0.09f:0.2f;
      float m=sstep(0.30f+e,0.30f-e,fabsf(u))*sstep(0.17f+e,0.17f-e,fabsf(v)); m*=0.55f+0.45f*sstep(-0.3f,0.3f,u+0.6f*v); c+=vec3(26.0f,23.0f,19.0f)*m*(sharp?1.0f:0.25f); } }
  if(sharp){ for(const Disc&d:discs){ float ca=dot(rd,d.d); if(ca>0.99f){ float ang=sqrtf(max(0.0f,2*(1-ca))); float rr=d.cr*gBokehScale; if(ang<rr*1.05f){ float e=ang/rr; c+=d.col*(sstep(1.05f,0.80f,e)*(0.70f+0.45f*e*e)); } } } }
  else c+=vec3(0.06f,0.04f,0.02f)*clampf(1-up,0,1);
  return c;
}
// ---------------- marching ----------------
struct Hit{ float t; int kind; int mat; };
static inline Hit march(vec3 ro,vec3 rd,float tmax,int maxSteps,bool syrup=true){
  Hit h; h.kind=0; h.mat=0; float t=0.002f;
  for(int i=0;i<maxSteps;i++){ Ev e=eval(ro+rd*t,syrup); float eps=0.0008f+0.00035f*t;
    if(e.dO<eps){ h.kind=1; h.mat=e.mat; h.t=t; return h; }
    if(syrup&&e.dS<eps){ h.kind=2; h.t=t; return h; }
    t+=syrup?min(e.dO,e.dS*0.75f):e.dO; if(t>tmax) break; }
  h.t=tmax; return h;
}
static inline float softShadow(vec3 ro,vec3 rd){ float res=1,t=0.03f,ph=1e9f; gExact=true; for(int i=0;i<56;i++){ float d=eval(ro+rd*t,false).dO; if(d<0.0008f){ gExact=false; return 0; } float y=d*d/(2*ph), dd=sqrtf(max(d*d-y*y,0.0f)); res=min(res,5.0f*dd/max(t-y,0.001f)); ph=d; t+=clampf(d*0.8f,0.02f,0.6f); if(t>26) break; } gExact=false; res=clampf(res,0,1); return res*res*(3-2*res); }
static inline float calcAO(vec3 p,vec3 n){ float o=0,sca=1; for(int i=1;i<=4;i++){ float h=0.06f+0.22f*i; float d=eval(p+n*h,false).dO; o+=(h-d)*sca; sca*=0.7f; } return clampf(1-0.9f*o,0.15f,1); }
static inline float syrupTowardLight(vec3 p,vec3 l){ // thickness of syrup between p and the key light (coarse)
  if(eval(p+l*0.45f).dS>0.75f) return 0; float acc=0; float t=0.04f; for(int i=0;i<6;i++){ float d=eval(p+l*t).dS; if(d<0) acc+=min(-d,0.15f)+0.07f; t+=0.18f; } return acc; }
// ---------------- materials ----------------
static vec3 shadeOpaque(vec3 p,vec3 rd,int mat,bool wet,float tIn){
  vec3 n=nrmO(p); vec3 alb(0.5f); float spec=0.04f, gloss=0.0f, wrap=0.15f; vec3 sss(0);
  if(mat==MAT_TABLE){
    float gr=fbm(vec3(p.x*0.35f,p.y*4.0f,1.7f),4), g2=fbm(vec3(p.x*0.08f+gr*0.6f,p.y*0.9f,4.2f),3);
    float plank=floorf(p.y/9.0f+100.0f); float hsh=hash3((int)plank,3,7); float seam=sstep(0.06f,0.0f,fabsf(p.y/9.0f+100.0f-plank-0.5f)*9.0f-4.42f);
    alb=mix(vec3(0.045f,0.022f,0.012f),vec3(0.13f,0.065f,0.03f),clampf(0.15f+0.9f*g2+0.35f*(gr-0.5f)+0.2f*(hsh-0.5f),0,1)); (void)seam;
    spec=0.035f; gloss=0.38f; float e=0.03f; float bx=fbm(vec3((p.x+e)*0.35f,p.y*4.0f,1.7f),3)-fbm(vec3((p.x-e)*0.35f,p.y*4.0f,1.7f),3), by=fbm(vec3(p.x*0.35f,(p.y+e)*4.0f,1.7f),3)-fbm(vec3(p.x*0.35f,(p.y-e)*4.0f,1.7f),3);
    n=normalize(n-vec3(bx,by,0)*0.07f);
  }else if(mat==MAT_PLATE||mat==MAT_SPOUT){ alb=(mat==MAT_SPOUT)?vec3(0.80f,0.77f,0.71f):vec3(0.70f,0.675f,0.63f); spec=0.05f; gloss=(mat==MAT_SPOUT)?0.9f:0.45f; wrap=0.2f; }
  else if(mat==MAT_PANCAKE){
    int i=(int)clampf(floorf((p.z-ZPL)/PC_DZ),0,NPC-1); float qx=p.x-PC_X[i],qy=p.y-PC_Y[i],qz=p.z-(ZPL+PC_HH+i*PC_DZ); float r=sqrtf(qx*qx+qy*qy);
    float face=sstep(0.30f,0.52f,fabsf(qz))*sstep(PC_R[i]-0.18f,PC_R[i]-0.75f,r);
    float n1=fbm(vec3(qx*0.55f,qy*0.55f,i*13.1f),2), n2=fbm(vec3(qx*5.0f,qy*5.0f,i*3.3f+qz*5.0f),3), n3=vnoise(vec3(qx*22,qy*22,qz*22+i));
    vec3 brown=mix(vec3(0.58f,0.29f,0.08f),vec3(0.27f,0.11f,0.03f),sstep(0.30f,0.72f,n1+0.35f*(n2-0.5f))*0.85f); brown=brown*(0.86f+0.28f*sstep(0.35f,0.7f,n3));
    brown=mix(brown,vec3(0.80f,0.52f,0.20f),sstep(PC_R[i]-1.3f,PC_R[i]-0.4f,r)*0.6f);
    vec3 side=mix(vec3(0.97f,0.80f,0.47f),vec3(0.62f,0.33f,0.10f),clampf(sstep(0.18f,0.60f,fabsf(qz))+0.35f*(n2-0.5f),0,1));
    side=side*(0.86f+0.14f*sstep(0.22f,0.5f,n3)); // pores
    alb=mix(side,brown,face); wrap=0.4f; spec=0.025f; gloss=0.0f; sss=alb*vec3(0.9f,0.5f,0.25f)*0.12f;
    float e=0.02f; vec3 q5(qx*5,qy*5,i*3.3f+qz*5); float b0=fbm(q5,3); vec3 gb(fbm(q5+vec3(e*5,0,0),3)-b0,fbm(q5+vec3(0,e*5,0),3)-b0,fbm(q5+vec3(0,0,e*5),3)-b0);
    n=normalize(n-gb*(1.3f+0.2f*(1-face)));
  }else if(mat==MAT_BUTTER){ alb=vec3(1.0f,0.84f,0.40f); wrap=0.8f; spec=0.05f; gloss=0.5f; sss=vec3(1.0f,0.78f,0.30f)*0.30f;
    float b0=fbm(p*3.0f,2); float e=0.03f; vec3 gb(fbm(p*3.0f+vec3(e,0,0),2)-b0,fbm(p*3.0f+vec3(0,e,0),2)-b0,fbm(p*3.0f+vec3(0,0,e),2)-b0); n=normalize(n-gb*1.5f);
  }else if(mat==MAT_BERRY){ int id=0; sdBerries(p,&id); vec3 c(BERRY[id].x,BERRY[id].y,BERRY[id].z); vec3 l=(p-c)/BERRY[id].r;
    vec3 cd=normalize(vec3(hash3(id,1,1)-0.5f,-(0.3f+0.5f*hash3(id,2,2)),0.45f+0.6f*hash3(id,3,3)));
    float bl=fbm(l*3.0f+vec3(id*7.0f),4); float bloom=sstep(0.22f,0.62f,bl+0.2f*l.z);
    alb=mix(vec3(0.022f,0.028f,0.11f),vec3(0.25f,0.31f,0.52f),bloom*(0.75f+0.25f*hash3(id,5,5)));
    float ca=dot(l,cd); float ang=acosf(clampf(ca,-1,1)); vec3 t1=normalize(cross(cd,vec3(0.3f,0.5f,0.8f))), t2=cross(cd,t1); float phi=atan2f(dot(l,t2),dot(l,t1));
    float star=0.30f+0.07f*cosf(5*phi); float crown=sstep(star+0.05f,star-0.03f,ang); float ring=sstep(0.10f,0.0f,fabsf(ang-star-0.03f));
    alb=mix(alb,vec3(0.015f,0.012f,0.03f),crown*0.9f); alb=mix(alb,vec3(0.10f,0.09f,0.16f),ring*0.5f*(1-crown));
    vec3 tang=normalize(l-cd*ca); n=normalize(n+tang*(ring*0.9f-crown*0.2f));
    spec=0.045f*(1-bloom*0.5f); gloss=0.62f*(1-bloom*0.55f); wrap=0.35f; }
  if(wet){ alb=alb*alb*0.6f+alb*0.4f; }
  float ndl=dot(n,LKEY); float dif=clampf((ndl+wrap)/(1+wrap),0,1);
  float sh=dif>0?softShadow(p+n*0.02f,LKEY):0; float ao=calcAO(p,n); if(gDbgMode==1) sh=1; if(gDbgMode==2) ao=1; if(gDbgMode==3){ return vec3(sh); } if(gDbgMode==4){ return n*0.5f+vec3(0.5f); }
  vec3 keyc=KEYCOL; if(!gShot1){ float th=wet?min(tIn*0.5f,0.25f):syrupTowardLight(p+n*0.02f,LKEY); if(th>0) keyc=keyc*vec3(expf(-SIGA.x*th),expf(-SIGA.y*th),expf(-SIGA.z*th)); }
  if(mat==MAT_TABLE){ float rr=sqrtf(p.x*p.x+(p.y-2)*(p.y-2)); keyc=keyc*(0.25f+0.75f*sstep(46.0f,10.0f,rr)); }
  vec3 col=alb*keyc*(dif*sh);
  col+=alb*FILLCOL*clampf(dot(n,LFILL)*0.6f+0.4f,0,1)*ao;
  vec3 amb=mix(vec3(0.07f,0.045f,0.03f),vec3(0.17f,0.12f,0.075f),n.z*0.5f+0.5f)+vec3(0.22f,0.14f,0.07f)*clampf(n.y,0,1); col+=alb*amb*ao;
  col+=sss*KEYCOL*clampf(0.5f-0.5f*ndl,0,1)*clampf(dot(rd,LKEY)*0.5f+0.6f,0,1)*(0.4f+0.6f*sh)*ao; // back-light bleed
  if(!wet){ vec3 rf=rd-n*(2*dot(rd,n)); float fr=spec+(1-spec)*powf(1-clampf(-dot(rd,n),0,1),5.0f);
    float occ=ao; if(gloss>0.4f){ Hit h=march(p+n*0.02f,rf,12.0f,24,false); if(h.kind==1) occ*=0.15f; }
    vec3 e=mix(env(rf,false),env(rf,true),gloss); col+=e*fr*occ*(0.25f+0.75f*gloss); }
  if(mat==MAT_TABLE){ col=mix(col,vec3(0.050f,0.027f,0.015f),sstep(8.0f,20.5f,p.y)); }
  return col;
}
static vec3 trace(vec3 ro,vec3 rd,int depth,float*depthOut);
static vec3 shadeSyrup(vec3 p,vec3 rd,int depth);
static vec3 shadeSyrup(vec3 p,vec3 rd,int depth){
  vec3 n=nrmS(p); float c=-dot(rd,n); if(c<0){ n=n-rd*(2*c*0+0); c=0.02f; }
  float F0=0.034f; float F=F0+(1-F0)*powf(1-clampf(c,0,1),5.0f);
  vec3 rf=normalize(rd+n*(2*c)); vec3 Lr;
  { Hit h=march(p+n*0.01f,rf,25.0f,48,true); if(h.kind==1) Lr=shadeOpaque(p+n*0.01f+rf*h.t,rf,h.mat,false,0); else if(h.kind==2){ if(depth<1) Lr=shadeSyrup(p+n*0.01f+rf*h.t,rf,depth+2); else Lr=env(rf,false)*0.4f+vec3(0.30f,0.13f,0.03f); } else Lr=env(rf,true); }
  // refraction
  float eta=1.0f/IOR; float k=1-eta*eta*(1-c*c); vec3 dir=normalize(rd*eta+n*(eta*c-sqrtf(max(k,0.0f))));
  vec3 q=p-n*0.012f; float tin=0; vec3 Lt(0); bool done=false;
  for(int bounce=0;bounce<3&&!done;bounce++){
    float t=0.0f; int kind=0; int mat=0;
    for(int i=0;i<70;i++){ Ev e=eval(q+dir*t); if(e.dO<0.0012f){kind=1;mat=e.mat;break;} if(e.dS>-0.0008f&&t>0.01f){kind=2;break;} t+=max(min(e.dO,-e.dS*0.8f),0.006f); if(t>14){kind=2;break;} }
    if(kind==1){ for(int k=0;k<3;k++) t+=eval(q+dir*t,false).dO; }
    tin+=t; vec3 x=q+dir*t;
    if(kind==1){ Lt=shadeOpaque(x,dir,mat,true,tin); done=true; }
    else{ vec3 n2=nrmS(x); float c2=dot(dir,n2); if(c2<0){ n2=-n2; c2=-c2; }
      float k2=1-IOR*IOR*(1-c2*c2);
      if(k2<0){ dir=normalize(dir-n2*(2*c2)); q=x-n2*0.012f; }
      else { vec3 od=normalize(dir*IOR-n2*(IOR*c2-sqrtf(k2))); 
        if(depth<2) Lt=trace(x+n2*0.012f,od,depth+1,nullptr); else Lt=env(od,true);
        done=true; }
    }
  }
  if(!done) Lt=vec3(0.25f,0.10f,0.02f);
  vec3 T(expf(-SIGA.x*tin),expf(-SIGA.y*tin),expf(-SIGA.z*tin));
  float fwd=max(dot(rd,LKEY),0.0f); vec3 glow=vec3(1.0f,0.30f,0.03f)*((1-expf(-0.9f*tin))*expf(-0.6f*tin)*(0.10f+0.9f*fwd*fwd)*(gShot1?0.55f:0.40f));
  return Lr*F+(Lt*T+glow)*(1-F);
}
static vec3 trace(vec3 ro,vec3 rd,int depth,float*depthOut){
  Hit h=march(ro,rd,gShot1?60.0f:220.0f,depth==0?200:80,true);
  if(depthOut) *depthOut=h.kind?h.t:1e9f;
  if(h.kind==0) return env(rd,true);
  vec3 p=ro+rd*h.t;
  if(h.kind==1) return shadeOpaque(p,rd,h.mat,false,0);
  return shadeSyrup(p,rd,depth);
}
// ---------------- camera / timeline ----------------
struct Cam{ vec3 pos,tgt; float fov,focus,fnum; };
static float lerpKeys(const float*k,int n,float t){ if(t<=k[0]) return k[1]; for(int i=0;i<n-1;i++){ if(t<=k[2*i+2]){ float w=(t-k[2*i])/(k[2*i+2]-k[2*i]); return k[2*i+1]+(k[2*i+3]-k[2*i+1])*w; } } return k[2*n-1]; }
static float tauOf(float t){
  static const float K[]={0,0.55f, 3.0f,1.70f, 4.3f,1.845f, 6.0f,1.912f, 6.25f,1.930f, 6.6f,1.99f, 7.2f,2.72f, 14.0f,10.2f, 20.0f,16.4f};
  return lerpKeys(K,9,t);
}
static inline float ease(float x){ x=clampf(x,0,1); return x*x*(3-2*x); }
static Cam camOf(float t){
  Cam c;
  if(t<6.0f){ float u=t/6.0f; float drop=max(gTipD-0.9f,0.0f)/2.3f*0.8f;
    c.tgt=vec3(LAND_X+0.25f,LAND_Y,ZS-0.55f-0.2f*u-2.0f*drop); c.pos=vec3(LAND_X+1.5f-0.5f*u,LAND_Y-13.5f+0.8f*u,ZS-0.25f-0.3f*u-1.5f*drop);
    c.fov=13.0f; c.focus=dot(vec3(LAND_X,LAND_Y,c.tgt.z)-c.pos,normalize(c.tgt-c.pos)); c.fnum=30; }
  else if(t<14.0f){ float u=(t-6.0f)/8.0f; float e=ease(u);
    c.tgt=vec3(0.1f+0.2f*u,-2.6f,7.45f-1.25f*e); c.pos=vec3(-3.6f+1.0f*u,-18.5f+1.4f*u,12.6f-0.9f*e);
    c.fov=27.0f; c.focus=dot(vec3(0.2f,mixf(-2.3f,-4.4f,sstep(0.25f,0.75f,u)),7.5f)-c.pos,normalize(c.tgt-c.pos)); c.fnum=13; }
  else { float u=(t-14.0f)/6.0f; float e=ease(u)*0.85f+u*0.15f;
    c.pos=mix(vec3(8.0f,-22.0f,12.0f),vec3(11.0f,-35.0f,16.5f),e); c.tgt=mix(vec3(0.4f,-1.0f,5.8f),vec3(1.4f,0.0f,4.0f),e);
    c.fov=25.0f; c.focus=dot(vec3(0.0f,-4.5f,6.0f)-c.pos,normalize(c.tgt-c.pos)); c.fnum=8; }
  return c;
}
// ---------------- main ----------------
static void writePPM(const char*fn,int W,int H,const vector<unsigned char>&d){ FILE*f=fopen(fn,"wb"); fprintf(f,"P6\n%d %d\n255\n",W,H); fwrite(d.data(),1,d.size(),f); fclose(f); }
int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"render f0 f1 scale [outdir] [step]\n"); return 1; }
  int f0=atoi(argv[1]), f1=atoi(argv[2]); float scale=atof(argv[3]); string od=argc>4?argv[4]:"out/frames"; int fstep=argc>5?atoi(argv[5]):1;
  int W=(int)(1920*scale+0.5f), H=(int)(1080*scale+0.5f);
  loadSims(); initEnv();
  vector<vec3> img((size_t)W*H), tmp((size_t)W*H); vector<float> dep((size_t)W*H), coc((size_t)W*H); vector<unsigned char> out((size_t)W*H*3);
  for(int fr=f0;fr<=f1;fr+=fstep){
    double tw=omp_get_wtime(); float t=fr/30.0f; float tau=tauOf(t); gShot1=(t<6.0f);
    setJet(tau); if(!gShot1) setFilm(tau);
    Cam c=camOf(t); gBokehScale=t<6?0.55f:(t<14?0.8f:0.6f);
    vec3 fw=normalize(c.tgt-c.pos), rt=normalize(cross(fw,vec3(0,0,1))), up=cross(rt,fw); float th=tanf(c.fov*0.5f*PI_F/180);
    auto shoot=[&](float px,float py,float*d)->vec3{ float sx=(2*px/W-1)*th*W/H, sy=(1-2*py/H)*th; vec3 rd=normalize(fw+rt*sx+up*sy); float tt; vec3 col=trace(c.pos,rd,0,&tt); if(d) *d=tt<1e8f?tt*dot(rd,fw):1e9f; return col; };
    if(getenv("DM")) gDbgMode=atoi(getenv("DM"));
    if(getenv("DBG")){ int dx,dy; sscanf(getenv("DBG"),"%d %d",&dx,&dy); float sx=(2*(dx+0.5f)/W-1)*th*W/H, sy=(1-2*(dy+0.5f)/H)*th; vec3 rd=normalize(fw+rt*sx+up*sy);
      Hit h=march(c.pos,rd,220,200,true); vec3 p=c.pos+rd*h.t; vec3 n=nrmO(p); Ev e=eval(p);
      fprintf(stderr,"DBG kind=%d mat=%d p=%.3f %.3f %.3f n=%.2f %.2f %.2f dO=%.4f dS=%.4f ao=%.2f r=%.3f\n",h.kind,h.mat,p.x,p.y,p.z,n.x,n.y,n.z,e.dO,e.dS,calcAO(p,n),sqrtf(p.x*p.x+p.y*p.y));
      for(float zz=7.3f;zz<8.4f;zz+=0.1f){ vec3 q(p.x,p.y,zz); Ev e2=eval(q); fprintf(stderr,"  z=%.2f h=%.3f dO=%.3f dS=%.3f dBu=%.3f dJ=%.3f\n",zz,filmH(q.x,q.y),e2.dO,e2.dS,sdButter(q),sdJet(q)); }
      for(int k=1;k<=4;k++){ float hh=0.06f+0.22f*k; fprintf(stderr,"  ao h=%.2f d=%.3f\n",hh,eval(p+n*hh,false).dO); } return 0; }
    #pragma omp parallel for schedule(dynamic,2)
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){ float d; img[(size_t)y*W+x]=shoot(x+0.5f,y+0.5f,&d); dep[(size_t)y*W+x]=d; }
    // adaptive AA on edges
    #pragma omp parallel for schedule(dynamic,2)
    for(int y=1;y<H-1;y++) for(int x=1;x<W-1;x++){ size_t i=(size_t)y*W+x; vec3 a=img[i]; float mx=0; 
      for(int k=0;k<4;k++){ size_t j=i+(k==0?1:k==1?-1:k==2?W:-W); vec3 b=img[j]; float la=a.x+a.y+a.z, lb=b.x+b.y+b.z; mx=max(mx,fabsf(la-lb)/(0.15f+min(la,lb))); }
      if(mx>0.30f){ static const float ox[3]={-0.3f,0.33f,0.05f}, oy[3]={0.1f,-0.25f,0.36f}; vec3 s=a; for(int k=0;k<3;k++) s+=shoot(x+0.5f+ox[k],y+0.5f+oy[k],nullptr); tmp[i]=s*0.25f; } else tmp[i]=a; }
    for(int y=1;y<H-1;y++) for(int x=1;x<W-1;x++) img[(size_t)y*W+x]=tmp[(size_t)y*W+x];
    // ---- depth of field ----
    float flen=1.2f/th; float Aap=flen/c.fnum; float maxR=30.0f*scale;
    for(size_t i=0;i<img.size();i++){ float d=dep[i]; float cc=0; if(d>=1e8f) d=300.0f; { cc=Aap*flen*fabsf(d-c.focus)/(d*(c.focus-flen))/2.4f*H*0.5f; } coc[i]=min(cc,dep[i]>=1e8f?7.0f*scale:maxR); }
    int TS=16, TW=(W+TS-1)/TS, THh=(H+TS-1)/TS; vector<float> tmax((size_t)TW*THh,0), tm2((size_t)TW*THh,0);
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){ float&v=tmax[(size_t)(y/TS)*TW+x/TS]; v=max(v,coc[(size_t)y*W+x]); }
    int dil=(int)ceilf(maxR/TS); for(int ty=0;ty<THh;ty++) for(int tx=0;tx<TW;tx++){ float m=0; for(int b=-dil;b<=dil;b++) for(int a=-dil;a<=dil;a++){ int yy=ty+b,xx=tx+a; if(yy<0||xx<0||yy>=THh||xx>=TW) continue; float v=tmax[(size_t)yy*TW+xx]; float dist=(max(abs(a),abs(b))-1)*TS; if(v>dist) m=max(m,v);} tm2[(size_t)ty*TW+tx]=m; }
    #pragma omp parallel for schedule(dynamic,2)
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){ size_t i=(size_t)y*W+x; float R=tm2[(size_t)(y/TS)*TW+x/TS]; if(R<0.6f){ tmp[i]=img[i]; continue; }
      int ir=(int)ceilf(R); vec3 s(0); float ws=0; float cp=coc[i], dp=dep[i];
      for(int b=-ir;b<=ir;b++){ int yy=y+b; if(yy<0||yy>=H) continue; for(int a=-ir;a<=ir;a++){ int xx=x+a; if(xx<0||xx>=W) continue; size_t j=(size_t)yy*W+xx;
        float cq=coc[j]; if(dep[j]>dp+0.3f) cq=min(cq,cp+0.5f); cq=max(cq,0.5f); float d2=(float)(a*a+b*b); float e=cq+0.5f; if(d2>e*e) continue;
        float w=clampf(e-sqrtf(d2),0,1)/(cq*cq+0.3f); s+=img[j]*w; ws+=w; } }
      tmp[i]=s/ws; }
    // ---- bloom (two radii, quarter res) ----
    int bw=W/4,bh=H/4; vector<vec3> bl((size_t)bw*bh),b2((size_t)bw*bh);
    for(int y=0;y<bh;y++) for(int x=0;x<bw;x++){ vec3 s(0); for(int b=0;b<4;b++) for(int a=0;a<4;a++){ vec3 v=tmp[(size_t)min(y*4+b,H-1)*W+min(x*4+a,W-1)]; float l=max(v.x,max(v.y,v.z)); s+=v*(l>1.0f?(l-1.0f)/l:0.0f)+v*0.03f; } bl[(size_t)y*bw+x]=s/16.0f; }
    auto blur=[&](vector<vec3>&src,vector<vec3>&dst,int rad){ vector<float> k(rad+1); float ks=0; for(int i=0;i<=rad;i++){ k[i]=expf(-3.0f*i*i/(float)(rad*rad)); ks+=(i?2:1)*k[i]; }
      #pragma omp parallel for
      for(int y=0;y<bh;y++) for(int x=0;x<bw;x++){ vec3 s(0); for(int a=-rad;a<=rad;a++){ int xx=min(max(x+a,0),bw-1); s+=src[(size_t)y*bw+xx]*k[abs(a)]; } dst[(size_t)y*bw+x]=s/ks; }
      #pragma omp parallel for
      for(int y=0;y<bh;y++) for(int x=0;x<bw;x++){ vec3 s(0); for(int a=-rad;a<=rad;a++){ int yy=min(max(y+a,0),bh-1); s+=dst[(size_t)yy*bw+x]*k[abs(a)]; } src[(size_t)y*bw+x]=s/ks; } };
    vector<vec3> blA=bl; blur(blA,b2,max(2,(int)(6*scale))); vector<vec3> blB=bl; blur(blB,b2,max(4,(int)(22*scale)));
    // ---- grade + tonemap ----
    #pragma omp parallel for
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){ size_t i=(size_t)y*W+x; float bx=(x+0.5f)/4-0.5f, by=(y+0.5f)/4-0.5f; int ix=min(max((int)bx,0),bw-2), iy=min(max((int)by,0),bh-2); float fx=clampf(bx-ix,0,1), fy=clampf(by-iy,0,1);
      auto smp=[&](vector<vec3>&B){ return (B[(size_t)iy*bw+ix]*(1-fx)+B[(size_t)iy*bw+ix+1]*fx)*(1-fy)+(B[(size_t)(iy+1)*bw+ix]*(1-fx)+B[(size_t)(iy+1)*bw+ix+1]*fx)*fy; };
      vec3 v=tmp[i]+smp(blA)*0.22f+smp(blB)*0.28f;
      float ux=(x+0.5f)/W-0.5f, uy=(y+0.5f)/H-0.5f; float vg=1-0.55f*powf(ux*ux*1.1f+uy*uy*1.6f,1.1f)*2.2f; v=v*max(vg,0.0f)*1.05f;
      float gr=(hash3(x,y,fr*7+1)+hash3(x+91,y+17,fr*7+3)-1.0f)*0.012f;
      float o[3]={v.x,v.y,v.z}; for(int k=0;k<3;k++){ float a=o[k]; a=(a*(2.51f*a+0.03f))/(a*(2.43f*a+0.59f)+0.14f); a=powf(clampf(a,0,1),1/2.2f); a=mixf(a,a*a*(3-2*a),0.22f)+gr; out[i*3+k]=(unsigned char)(clampf(a,0,1)*255+0.5f); } }
    char fn[512]; snprintf(fn,512,"%s/f%04d.ppm",od.c_str(),fr); writePPM(fn,W,H,out);
    fprintf(stderr,"frame %d t=%.2f tau=%.3f  %.1fs\n",fr,t,tau,omp_get_wtime()-tw);
  }
}
