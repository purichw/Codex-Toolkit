#pragma once
#include "umbra.hpp"
// Grid of light density: project bent sunlight from the moving boundary onto five depths.
struct Flux{
 static constexpr int S=472,L=5;
 static constexpr float cell=.09375f;
 vector<float> flux;
 float surface(float x,float z)const{
  return swell(x,z,sec)+.035f*sinf(4.4f*x+1.8f*z+6.39f*sec)
   +.052f*(fb(x*2.46f-.416f*sec,z*2.46f+.848f*sec)-.5f);
 }
 float depth(int k)const{return 1.5f+k*2.15f;}
 void update(){
  sunmap.update();
  flux.assign(S*S*L,0);
  // A ray refracts only once. Cache its origin and direction for all five
  // target depths. The splat order in each plane stays deterministic.
  constexpr int edge=2*S+36;
  struct Bend{V start,step;};
  vector<Bend> bends(edge*edge);
  parallel(edge,[&](int row){
   int j=row-18;
   for(int i=-18;i<2*S+18;i++){
    float x=(i*.5f-S/2)*cell,z=(j*.5f-S/2)*cell+18;
    float a=surface(x,z),ax=surface(x+.051f,z),az=surface(x,z+.051f);
    V up=norm(V((a-ax)/.051f,1,(a-az)/.051f));
    float d=dot(up,sun),eta=.7502f;
    V ray=-sun*eta+up*(eta*d-sqrtf(1-eta*eta*(1-d*d)));
    bends[row*edge+i+18]={V(x,a,z),ray/ray.y};
   }
  });
  parallel(L,[&](int k){
   for(auto& b:bends){
    V p=b.start-b.step*(depth(k)+b.start.y);
    float u=p.x/cell+S/2,v=(p.z-18)/cell+S/2;
    int l=int(floorf(u)),m=int(floorf(v));
    if(l<0||m<0||l>=S-1||m>=S-1)continue;
    u-=l;v-=m;int n=(k*S+m)*S+l;
    flux[n]+=.25f*(1-u)*(1-v);flux[n+1]+=.25f*u*(1-v);
    flux[n+S]+=.25f*(1-u)*v;flux[n+S+1]+=.25f*u*v;
   }
  });
 }
 float get(V p)const{
  float u=p.x/cell+S/2,v=(p.z-18)/cell+S/2;
  int a=floorf(u),b=floorf(v);
  if(a<0||b<0||a>=S-1||b>=S-1)return 1;
  u-=a;v-=b;
  float l=clamp((16.81f-p.y)/2.15f,0.f,L-1.001f);int k=int(l);
  auto layer=[&](int m){
   int n=(m*S+b)*S+a;
   return lerp2(lerp2(flux[n],flux[n+1],u),lerp2(flux[n+S],flux[n+S+1],u),v);
  };
  return lerp2(layer(k),layer(k+1),l-k);
 }
} flux;
