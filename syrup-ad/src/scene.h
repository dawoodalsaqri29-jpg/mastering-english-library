// Shared scene geometry (signed distance fields) for the film simulator and the renderer.
#pragma once
#include <cmath>
#include <algorithm>
struct vec3{ float x,y,z; vec3():x(0),y(0),z(0){} vec3(float a):x(a),y(a),z(a){} vec3(float a,float b,float c):x(a),y(b),z(c){} };
static inline vec3 operator+(vec3 a,vec3 b){return vec3(a.x+b.x,a.y+b.y,a.z+b.z);} 
static inline vec3 operator-(vec3 a,vec3 b){return vec3(a.x-b.x,a.y-b.y,a.z-b.z);} 
static inline vec3 operator*(vec3 a,vec3 b){return vec3(a.x*b.x,a.y*b.y,a.z*b.z);} 
static inline vec3 operator*(vec3 a,float s){return vec3(a.x*s,a.y*s,a.z*s);} 
static inline vec3 operator*(float s,vec3 a){return vec3(a.x*s,a.y*s,a.z*s);} 
static inline vec3 operator/(vec3 a,float s){return vec3(a.x/s,a.y/s,a.z/s);} 
static inline vec3 operator-(vec3 a){return vec3(-a.x,-a.y,-a.z);} 
static inline vec3& operator+=(vec3&a,vec3 b){a.x+=b.x;a.y+=b.y;a.z+=b.z;return a;}
static inline vec3& operator*=(vec3&a,float s){a.x*=s;a.y*=s;a.z*=s;return a;}
static inline float dot(vec3 a,vec3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline vec3 cross(vec3 a,vec3 b){return vec3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} 
static inline float length(vec3 a){return sqrtf(dot(a,a));}
static inline vec3 normalize(vec3 a){return a/(length(a)+1e-20f);} 
static inline float clampf(float x,float a,float b){return x<a?a:(x>b?b:x);} 
static inline float mixf(float a,float b,float t){return a+(b-a)*t;}
static inline vec3 mix(vec3 a,vec3 b,float t){return a+(b-a)*t;}
static inline float sstep(float a,float b,float x){ x=clampf((x-a)/(b-a),0,1); return x*x*(3-2*x);} 
static inline float smin(float a,float b,float k){ float h=std::max(k-fabsf(a-b),0.0f)/k; return std::min(a,b)-h*h*k*0.25f; }
static const float PI_F=3.14159265f;
// ---- noise ----
static inline float hash3(int x,int y,int z){ unsigned n=(unsigned)x*73856093u^(unsigned)y*19349663u^(unsigned)z*83492791u; n=(n^(n>>13))*1274126177u; n^=n>>16; return (n&0xffffff)/16777216.0f; }
static inline float vnoise(vec3 p){ int ix=(int)floorf(p.x),iy=(int)floorf(p.y),iz=(int)floorf(p.z); float fx=p.x-ix,fy=p.y-iy,fz=p.z-iz;
  float ux=fx*fx*(3-2*fx),uy=fy*fy*(3-2*fy),uz=fz*fz*(3-2*fz);
  float a=hash3(ix,iy,iz),b=hash3(ix+1,iy,iz),c=hash3(ix,iy+1,iz),d=hash3(ix+1,iy+1,iz);
  float e=hash3(ix,iy,iz+1),f=hash3(ix+1,iy,iz+1),g=hash3(ix,iy+1,iz+1),h=hash3(ix+1,iy+1,iz+1);
  return mixf(mixf(mixf(a,b,ux),mixf(c,d,ux),uy),mixf(mixf(e,f,ux),mixf(g,h,ux),uy),uz); }
static inline float fbm(vec3 p,int oct){ float s=0,a=0.5f; for(int i=0;i<oct;i++){ s+=a*vnoise(p); p=p*2.03f+vec3(11.3f,7.1f,3.7f); a*=0.5f;} return s; }
// ---- layout constants (cm, z up) ----
static const float RP=6.0f, RC=0.5f, RB=0.4f, ZPL=0.9f;
static const int NPC=5; static const float PC_HH=0.65f, PC_DZ=1.27f;
static const float ZTOP=ZPL+2*PC_HH+(NPC-1)*PC_DZ; // 7.28
static const float PC_R[NPC]={5.85f,5.7f,5.95f,5.75f,6.0f};
static const float PC_X[NPC]={0.15f,-0.2f,0.1f,-0.12f,0.0f};
static const float PC_Y[NPC]={-0.1f,0.12f,0.2f,-0.15f,0.0f};
static const vec3 BUT_C(0.3f,-1.7f,ZTOP+0.30f); static const vec3 BUT_H(1.25f,1.25f,0.36f); static const float BUT_YAW=0.5f, BUT_R=0.27f;
static const float LAND_X=0.2f, LAND_Y=-1.8f, LAND_Z=ZTOP+0.66f;
struct Berry{ float x,y,z,r; };
static const int NBERRY=14;
static const Berry BERRY[NBERRY]={
 {-1.75f,-0.9f,ZTOP+0.62f,0.66f},{2.2f,-0.7f,ZTOP+0.58f,0.62f},{1.3f,0.9f,ZTOP+0.66f,0.70f},{-0.5f,0.6f,ZTOP+0.60f,0.64f},
 {-2.3f,0.9f,ZTOP+0.56f,0.60f},{0.4f,1.9f,ZTOP+0.62f,0.66f},{0.45f,1.1f,ZTOP+0.62f+0.95f,0.62f},
 {-7.3f,-2.4f,ZPL+0.64f,0.66f},{7.5f,-1.6f,ZPL+0.60f,0.62f},{6.3f,-4.4f,ZPL+0.58f,0.60f},{-5.6f,-5.3f,ZPL+0.62f,0.64f},
 {-13.0f,-4.5f,0.64f,0.64f},{12.6f,-6.5f,0.60f,0.60f},{14.2f,-4.9f,0.66f,0.66f}};
// ---- primitives ----
static inline float wob(float th,int i){ return 0.012f*sinf(3*th+1.3f*i)+0.008f*sinf(5*th+2.1f*i+1)+0.006f*sinf(8*th+0.7f*i+2); }
static inline float sdPancake(vec3 p,int i){
  float qx=p.x-PC_X[i],qy=p.y-PC_Y[i],qz=p.z-(ZPL+PC_HH+i*PC_DZ);
  float r=sqrtf(qx*qx+qy*qy); float R=PC_R[i];
  if(fabsf(r-R)<1.2f){ float th=atan2f(qy,qx); R*=1+wob(th,i); }
  float hv=(i<NPC-1)?0.16f*(vnoise(vec3(qx*0.30f+3.1f*i,qy*0.30f,i*5.1f))-0.5f):0.0f; // lumpy thickness (top one stays flat for the pour)
  float dx=r-(R-RC), dz=fabsf(qz-hv*0.5f)-(PC_HH+hv*0.5f-RC);
  float ox=std::max(dx,0.0f), oz=std::max(dz,0.0f);
  float d=(sqrtf(ox*ox+oz*oz)+std::min(std::max(dx,dz),0.0f)-RC)*0.97f;
  if(d<0.3f && d>-0.3f){ d+=0.05f*(vnoise(vec3(qx*0.8f,qy*0.8f,i*7.3f))-0.5f)*sstep(0.3f,0.6f,fabsf(qz))*sstep(0.3f,0.1f,fabsf(d)); }
  return d;
}
static inline float sdStack(vec3 p,float k){
  float rr=sqrtf(p.x*p.x+p.y*p.y); float bd=std::max(rr-6.6f,std::max(p.z-(ZTOP+0.15f),ZPL-0.2f-p.z));
  if(bd>0.6f) return bd-0.3f;
  float d=1e9f; for(int i=0;i<NPC;i++){ float di=sdPancake(p,i); d=(k>0.001f)?smin(d,di,k):std::min(d,di);} return d;
}
static inline float sdSeg2(float px,float py,float ax,float ay,float bx,float by){ float ex=bx-ax,ey=by-ay,wx=px-ax,wy=py-ay; float t=clampf((wx*ex+wy*ey)/(ex*ex+ey*ey),0,1); float dx=wx-ex*t,dy=wy-ey*t; return sqrtf(dx*dx+dy*dy); }
static inline float sdPlate(vec3 p){
  float r=sqrtf(p.x*p.x+p.y*p.y);
  if(r>12.3f||p.z>2.9f) return std::max(r-11.7f,p.z-2.3f);
  float d=std::min(std::min(sdSeg2(r,p.z,0,0.75f,8.2f,0.75f),sdSeg2(r,p.z,8.2f,0.75f,9.4f,1.0f)),sdSeg2(r,p.z,9.4f,1.0f,11.4f,1.95f))-0.15f;
  float fx=std::max(r-5.3f,0.0f), fz=std::max(fabsf(p.z-0.35f)-0.15f,0.0f); float foot=sqrtf(fx*fx+fz*fz)-0.2f;
  return smin(d,foot,0.2f);
}
static inline float sdButter(vec3 p){
  vec3 q=p-BUT_C; float c=cosf(BUT_YAW),s=sinf(BUT_YAW); float x=c*q.x+s*q.y,y=-s*q.x+c*q.y;
  float taper=1.0f+0.10f*(q.z/BUT_H.z); // slumped: wider at the base
  float dx=fabsf(x)-(BUT_H.x*(1.05f-0.07f*taper)-BUT_R), dy=fabsf(y)-(BUT_H.y*(1.05f-0.07f*taper)-BUT_R), dz=fabsf(q.z)-(BUT_H.z-BUT_R);
  float ox=std::max(dx,0.0f),oy=std::max(dy,0.0f),oz=std::max(dz,0.0f);
  return sqrtf(ox*ox+oy*oy+oz*oz)+std::min(std::max(dx,std::max(dy,dz)),0.0f)-BUT_R;
}
static inline float sdBerries(vec3 p,int*id=nullptr){
  float d=1e9f; for(int i=0;i<NBERRY;i++){ float dx=p.x-BERRY[i].x,dy=p.y-BERRY[i].y,dz=p.z-BERRY[i].z; float di=sqrtf(dx*dx+dy*dy+dz*dz)-BERRY[i].r; if(di<d){d=di; if(id)*id=i;} } return d; }
// substrate the syrup film runs over (everything solid)
static inline float sdSubstrate(vec3 p){
  float d=smin(sdStack(p,0.3f),sdPlate(p),0.25f);
  d=smin(d,sdButter(p),0.12f); d=std::min(d,sdBerries(p)); return std::min(d,p.z);
}
// ---- idealised revolved profile the film lives on: arc length s <-> (r,z) ----
static const float S1=RP-RC, S2=S1+RC*PI_F/2, HS=(ZTOP-ZPL)-RC-RB, S3=S2+HS, S4=S3+RB*PI_F/2;
static inline void profPoint(float s,float&r,float&z,float&nr,float&nz){
  if(s<S1){r=s;z=ZTOP;nr=0;nz=1;}
  else if(s<S2){float f=(s-S1)/RC; r=S1+RC*sinf(f); z=ZTOP-RC*(1-cosf(f)); nr=sinf(f); nz=cosf(f);} 
  else if(s<S3){r=RP; z=ZTOP-RC-(s-S2); nr=1; nz=0;}
  else if(s<S4){float f=(s-S3)/RB; r=RP+RB*(1-cosf(f)); z=ZPL+RB*(1-sinf(f)); nr=cosf(f); nz=sinf(f);} 
  else {r=RP+RB+(s-S4); z=ZPL; nr=0; nz=1;}
}
static inline float profS(float r,float z){
  float zc=ZTOP-RC, zb=ZPL+RB;
  if(z>=zc){ if(r<=S1) return r; return S1+RC*atan2f(r-S1,z-zc); }
  if(r<RP+RB){ if(z>zb) return S2+(zc-z); return S3+RB*clampf(atan2f(zb-z,RP+RB-r),0,PI_F/2); }
  if(z>zb && (z-zb)>(r-(RP+RB))) return S2+(zc-z);
  return S4+r-(RP+RB);
}
