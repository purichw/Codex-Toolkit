#pragma once
// World metres, Y up, camera looking along positive Z.
#include <numeric>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <chrono>
#include <vector>
#include <string>
#include <thread>
#include <atomic>
#include <fstream>
#include <cassert>
using namespace std;
using Clock=std::chrono::steady_clock;
double elapsed(Clock::time_point base){return chrono::duration<double>(Clock::now()-base).count();}
constexpr float pi=3.14159265359f, tau=2*pi;
struct V{
 float x,y,z;
 constexpr V(float a=0):x(a),y(a),z(a){}
 constexpr V(float a,float b,float c):x(a),y(b),z(c){}
 V operator+(V b) const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b) const{return {x-b.x,y-b.y,z-b.z};}
 V operator-() const{return {-x,-y,-z};}
 V operator*(V b) const{return {x*b.x,y*b.y,z*b.z};}
 V operator*(float s) const{return {x*s,y*s,z*s};}
 V operator/(float s) const{return *this*(1.f/s);}
 V &operator+=(V b){return *this=*this+b;}
 V &operator-=(V b){return *this=*this-b;}
 V &operator*=(V b){return *this=*this*b;}
};
constexpr V X(1,0,0), Y(0,1,0), Z(0,0,1);
V operator*(float s,V a){return a*s;}
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
float sq(float x){return x*x;}
float mag(V a){return sqrtf(dot(a,a));}
V norm(V a){return a/sqrtf(dot(a,a)+1.e-18f);}
V reflect(V d,V n){return d-n*(2*dot(d,n));}
float sat(float x){return clamp(x,0.f,1.f);}
float fract(float x){return x-floorf(x);}
float smooth(float a,float b,float x){float t=sat((x-a)/(b-a));return t*t*(3-2*t);}
float gauss(float a){return expf(-a*a);}
float luma(V a){return a.x*.2126f+a.y*.7152f+a.z*.0722f;}
template<typename T>T lerp2(T a,T b,float t){return a+(b-a)*t;}
float lerp2(float a,float b,float t){return a+(b-a)*t;}
V color(unsigned a){V v((a>>16)&255,(a>>8)&255,a&255);v=v/255;return v*v;}
V linearToFilm(V v){
 auto tonemap=[](float x){x=max(0.f,x);return sqrtf(sat(x*(1.15f+.16f*x)/(1+.74f*x+.15f*x*x)));};
 return {tonemap(v.x),tonemap(v.y),tonemap(v.z)};
}
struct Rng{
 uint32_t s;
 Rng(unsigned s=1729):s(s){}
 float rnd(){s=s*1664525u+1013904223u;return float(s>>8)*5.96046447754e-8f;}
 float operator()(float a=0,float b=1){return a+(b-a)*rnd();}
};
unsigned hash32(unsigned x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);}
float texel[512*512];
void initnoise(){Rng g(216031);for(auto &i:texel)i=g();}
float noise(float x,float y){
 int a=int(floorf(x)),b=int(floorf(y));x-=a;y-=b;x*=x*(3-2*x);y*=y*(3-2*y);
 int i=a&511,j=(a+1)&511,k=(b&511)<<9,l=((b+1)&511)<<9;
 return lerp2(lerp2(texel[k+i],texel[k+j],x),lerp2(texel[l+i],texel[l+j],x),y);
}
float fb(float x,float y){
 return .535f*noise(x,y)+.265f*noise(-1.4f*x+1.47f*y,1.47f*x+1.4f*y)
       +.138f*noise(x*4.37f,y*4.37f)+.062f*noise(x*8.1f+y*3.9f,y*8.1f-x*3.9f);
}
float n3(V p){
 int k=int(floorf(p.z));float t=p.z-k; t=t*t*(3-2*t);
 float u=p.x+(k&511)*37,v=p.y+(k&511)*79;
 return lerp2(noise(u,v),noise(u+37,v+79),t);
}
float f3(V p){return .53f*n3(p)+.275f*n3(p*2.116f)+.133f*n3(p*4.183f)+.062f*n3(p*8.617f);}
int NTHREAD=5;
template<class F>void parallel(int n,F f){
 atomic_int row{0};vector<thread> pool;
 for(int j=0;j<NTHREAD;j++)pool.emplace_back([&]{for(;;){int r=row++;if(r>=n)return;f(r);}});
 for(auto& t:pool)t.join();
}
enum Type { SKY,TAIL,HIDE,FIN,PEARL,PUPIL,LINE,FISH };
struct Vertex{V p,n;float u,v;};
struct Face{unsigned a,b,c;Type type;V albedo;};
struct Hit{
 V p,n,g,albedo;float u,v,t=1e6f;Type type=SKY;
};
struct Mesh{
 vector<Vertex> v;
 vector<Face> f;

 void reset(){nodes.clear();v.clear();f.clear();}
 unsigned add(V p,V n=0,float u=0,float w=0){v.push_back({p,n,u,w});return v.size()-1;}
 void tri(unsigned a,unsigned b,unsigned c,Type t,V alb){
  f.push_back({a,b,c,t,alb});
  V n=cross(v[b].p-v[a].p,v[c].p-v[a].p);
  v[a].n+=n;v[b].n+=n;v[c].n+=n;
 }
 void facet(V a,V b,V c,Type t,V alb){
  unsigned k=add(a);add(b);add(c);tri(k,k+1,k+2,t,alb);
 }
 template<class Func> void patch(int nx,int ny,Type t,V alb,Func fn,bool loop=false){
  unsigned start=v.size();
  for(int y=0;y<=ny;y++)for(int x=0;x<=nx;x++){
   float u=float(x)/nx,w=float(y)/ny;
   unsigned i=add(fn(u,w),0,u,w);
   if(x&&y){unsigned j=i-nx-1;tri(j-1,j,i,t,alb);tri(j-1,i,i-1,t,alb);}
  }
  if(loop)for(int y=0;y<=ny;y++){
   unsigned a=start+y*(nx+1),b=a+nx;
   v[a].n=v[b].n=v[a].n+v[b].n;
  }
  for(unsigned i=start;i<v.size();i++)v[i].n=norm(v[i].n);
 }
 void pebble(V c,V size,Type t,V alb,int seg=8){
  patch(seg,max(3,seg/2),t,alb,[&](float u,float w){
   float a=u*tau,b=pi*(w-.5f);return c+size*V(cosf(a)*cosf(b),sinf(b),sinf(a)*cosf(b));},true);
 }
 #include "accelerator.inc"
};
int frameNumber=0;
float sec=0;
unsigned fishSeed=417;
bool noWhale=false,noFish=false;
V sun=norm(V(.221f,1,-.228f));
Mesh whale,shoal;
