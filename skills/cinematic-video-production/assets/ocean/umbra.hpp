#pragma once
// A volume of parallel rays, lower boundary set below the deepest flipper.
// Each sample records the true first vertical height along the incident light.
// Disc filtering approximates the width of the key. Coordinates are world metres.
struct SunMap {
 static constexpr int cols=448,rows=314;
 static constexpr float scale=21.21f;
 float heights[cols*rows];
 float origin;
 bool enabled=false;
 void update(){
  enabled=!whale.nodes.empty();
  if(!enabled)return;
  origin=cx(sec)-1.96f;
  parallel(rows,[&](int j){
   for(int i=0;i<cols;i++){
    V p(origin+(i-cols*.5f)/scale,6.f,18.11f+(j-rows*.5f)/scale);
    Hit h;
    heights[i+j*cols]=whale.hit(p,sun,h)?h.p.y:0.f;
   }
  });
 }
 float shade(V p)const{
  if(!enabled||p.y>16.61f||p.z>26.f||p.z<10.68f)return 1;
  V q=p+sun*((6-p.y)/sun.y);
  float a=cols*.5f+scale*(q.x-origin),b=rows*.5f+scale*(q.z-18.11f);
  int i=int(a),j=int(b);
  if(i<4||j<4||i+4>=cols||j+4>=rows)return 1;
  int k=j*cols+i;
  float u=a-i,v=b-j;
  auto deep=[&](int t){return heights[t]>p.y?.16f:1.f;};
  auto sample=[&](int p){return lerp2(lerp2(deep(p),deep(p+1),u),lerp2(deep(p+cols),deep(p+cols+1),u),v);};
  float w=sample(k)*.347f;
  for(int d:{-2,2,-2*cols,2*cols})w+=sample(k+d)*.108f;
  for(int d:{-3*cols-2,-3*cols+2,3*cols-2,3*cols+2})w+=sample(k+d)*.05525f;
  return w;
 }
} sunmap;
