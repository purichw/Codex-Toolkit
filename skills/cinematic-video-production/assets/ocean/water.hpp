#pragma once
// A separate, fully submerged camera. The illuminated patch is in world
// coordinates, so it travels across the whale instead of sticking to the lens.
struct Water {
 V key{8.f,18.31f,17.18f};
 V light{.521f,1.08f,.972f};
 V scatter{.0053f,.086f,.121f};
 V transmission{.94f,1.03f,1.f};
 V deep{.0011f,.013f,.029f};
 void layout(string grade,float offset){
  key.x=offset;
  if(grade=="glacier"){
   light=V(.519f,.808f,1.28f);transmission=V(.734f,.89f,1.177f);
   scatter=V(.0073f,.059f,.148f);deep=V(.0014f,.0089f,.034f);
  }
  if(grade=="dusk"){
   light=V(2.37f,1.166f,.613f);transmission=V(1.04f,.858f,.929f);
   scatter=V(.015f,.069f,.102f);deep=V(.0076f,.009f,.028f);
  }
 }
 float opening(V p)const{
  return gauss((p.x-key.x)*.141f)*gauss((p.z-key.z)*.12f);
 }
 // Soft skylight from a second opening. Small folds move independently
 // from the longer wavelengths used in the refraction map.
 V ceiling(V p,V ray)const{
  float x=p.x,z=p.z;
  float m=fb(x*.53f+.27f*sec,z*1.76f+.34f*sec);
  float k=fb(x*1.64f+m-sec*.27f,z*4.16f+2*m+sec*.81f);
  float a=fb(x*5.82f+k*4.3f-sec*.76f,z*4.39f+m*8+sec*.43f);
  float crest=powf(sat((a*.55f+k*.8f+m*.35f-.74f)*2.11f),2.9f);
  float source=opening(p);
  float veil=gauss((x-key.x+6.5f)*.096f)*gauss((z-19.12f)*.157f);
  float ripples=fb(.391f*x+.633f*m+.097f*sec,2.348f*z+.362f*sec);
  float vein=powf(sat(1-abs(.483f-.627f*k-.373f*a)*6.f),2.29f);
  V col=V(.003f,.041f,.079f)*(.27f+m*.94f)+V(.009f,.151f,.161f)*(k*.38f+crest*1.6f)
       +V(.023f,.14f,.174f)*(.53f+vein+.48f*k);
  float brilliance=(.38f+1.16f*k+2.75f*crest+.319f*vein)*(1.06f+.53f*(a-.5f));
  col+=light*(source*brilliance+veil*.419f*sq(.31f+.67f*k+.19f*crest));
  col*=.612f+.639f*ripples;
  return col*transmission*(.75f+.87f*max(0.f,ray.y));
 }
 // Store the integral of the participating medium, not the final light.
 // Lookup terminates at the frontmost mesh, even for silhouette subpixels.
 // The grid is jitter free. Each shaft remains registered to world space.
 static constexpr int segments=40;
 using Beam=array<float,segments+1>;
 vector<Beam> beams;
 int cols=0,rows=0;
 template<class Camera>void scatterLight(const Camera& lens,int width,int height){
  cols=min(513,width/3+1);rows=min(289,height/3+1);
  beams.resize(cols*rows);
  parallel(rows,[&](int j){for(int i=0;i<cols;i++){
   V direction=lens.ray(float(i)/(cols-1),float(j)/(rows-1));
   auto &ray=beams[i+j*cols];
   ray[0]=0;
   for(int s=1;s<=segments;s++){
    float a=0;
    for(float offset:{.125f,.375f,.625f,.875f}){
     V q=lens.eye+direction*(s-offset);
     if(q.y>18.55f||q.y<2.f||q.z>34.f)continue;
     V top=q+sun*((18.31f-q.y)/sun.y);
     float u=top.x,v=top.z;
     float beam=opening(top);
     float halo=.19f*gauss((u-key.x+5.8f)*.11f)*gauss((v-key.z-3.f)*.147f);
     if(beam+halo<.002f)continue;
     float g=noise(u*3.93f+sec*.42f,v*.171f+.11f*sec)*.76f
           +noise(u*1.48f-sec*.21f,v*.093f-sec*.19f)*.58f;
     float c=noise(u*.418f+.067f*sec,v*.294f-.094f*sec);
     float b=noise(u*2.894f+sec*.283f+c,v*.81f+sec*.184f);
     float aperture=.37f+.84f*sq(.24f+c)*smooth(.132f,.674f,b);
     float depth=smooth(4.3f,17.3f,q.y);
     a+=(beam+halo)*sunmap.shade(q)*(.109f+1.116f*sq(g*g))*aperture*(.37f+.83f*depth);
    }
    ray[s]=ray[s-1]+a*.25f;
   }
  }});
 }
 float integral(float x,float y,float z)const{
  x*=cols-1;y*=rows-1;z=min(float(segments),z);
  int i=min(cols-2,int(x)),j=min(rows-2,int(y)),k=min(segments-1,int(z));
  auto sample=[&](int u,int v){auto &s=beams[u+v*cols];return lerp2(s[k],s[k+1],z-k);};
  float a=lerp2(sample(i,j),sample(i+1,j),x-i);
  float b=lerp2(sample(i,j+1),sample(i+1,j+1),x-i);
  return lerp2(a,b,y-j);
 }
 V radiance(V o,V d,float& z,float x,float y)const{
  float path=47.f;
  if(d.y>.135f){
   path=(18.31f-o.y)/d.y;
   for(int k=0;k<3;k++){
    V p=o+d*path;
    path=(upper(p.x,p.z,sec)-o.y)/d.y;
   }
  }
  Hit h;h.t=min(path,47.f);
  whale.hit(o,d,h);shoal.hit(o,d,h);z=h.t;
  bool body=h.type!=SKY;
  V end=o+d*z;
  float uplight=smooth(-.16f,.453f,d.y);
  float show=body?0:smooth(46.f,26.f,path)*smooth(.12f,.35f,d.y);
  V base=body?shadeAnimal(h,d):deep;
  if(show>0)base=lerp2(deep,ceiling(end,d),show);
  float mass=integral(x,y,z);
  if(h.type==FISH){
   float extinction=expf(-z*.051f);
   float metallic=powf(sat(dot(reflect(d,h.n),norm(V(.081f,.94f,-.461f)))),9.f);
   base=base*V(.558f,.781f,.833f)*(.38f+.84f*extinction)
        +light*((.391f+metallic)*metallic*extinction);
  }
  float t=body?expf(-.016f*z):expf(-.024f*z);
  V fine=lerp2(deep,scatter,.17f+.77f*uplight);
  V water=lerp2(fine,base,t);
  water+=light*(mass*(body?.0091f:.029f))*V(.56f,1,.972f);
  return water;
 }
} water;
