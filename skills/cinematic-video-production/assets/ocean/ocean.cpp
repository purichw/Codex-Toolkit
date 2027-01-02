// Before It Falls • free-swimming unit. The Python driver invokes this
// 16:9 RGB24 renderer. No disk or network input from this executable.
#include "leviathan.hpp"
#include "flux.hpp"
#include "creature.hpp"
#include "water.hpp"
#include "lens.hpp"

struct Lens{
 V eye,forward,right,up;
 float focal;
 void expose(string view,float zoom){
  V aim;
  float x=cx(sec),k=smooth(0,4,sec);
  if(view=="lock"){
   eye={1.534f,8.647f,-4.95f};
   aim={-.501f,12.47f,17.f};focal=23.f/36;
  }else if(view=="portrait"){
   eye={x*.641f+6.139f,9.533f,6.381f+k*1.171f};
   aim={x+4.874f,12.84f,16.781f};focal=35.f/36;
  }else{
   // Move across the near school more slowly than the spine. The key
   // is ahead of the whale and its reflection travels through the shot.
   eye={-.882f+x*.272f+1.441f*k,8.133f+.646f*k,-4.318f+3.13f*k};
   aim={x*.72f+.414f,12.56f+.443f*k,17.03f};focal=29.f/36;
  }
  focal*=zoom;
  forward=norm(aim-eye);right=norm(cross(Y,forward));up=norm(cross(forward,right));
 }
 V ray(float x,float y)const{
  return norm(forward*focal+right*(x-.5f)+up*((.5f-y)*.5625f));
 }
} lens;

int W,H,spp;
vector<float> depths;
vector<unsigned char> pixels;
vector<V> frame;
float gain;
// Seed suspended particles once in world space. Near particles have large,
// soft circles of confusion, and parallax distinct from distant motes.
// The nearest subpixel depth prevents particles ghosting through the mesh.
void marineSnow(){
 Rng r(113427);
 for(int j=0;j<6270;j++){
  float seed=r(0,6.283f),dust=r(.00047f,.0036f);
  V q(r(-17,17)+.121f*sec+.087f*sinf(.7f*sec+seed),
      r(5,18)-sec*r(.019f,.089f),r(-5.f,32.f)+.166f*sec);
  V p=q-lens.eye;
  float z=dot(p,lens.forward);
  if(z<1.f)continue;
  float x=W*(.5f+lens.focal*dot(p,lens.right)/z);
  float y=H*.5f-W*lens.focal*dot(p,lens.up)/z;
  if(x<0||x>=W||y<0||y>=H)continue;
  float depth=mag(p);
  float blur=W*.0035f*abs(1.f/15.f-1.f/z);
  float size=W*lens.focal*dust/z;
  float radius=sqrtf(.212f+sq(size)+sq(blur));
  float sunLit=water.opening(q+sun*((18.31f-q.y)/sun.y))*sunmap.shade(q);
  float shine=(.091f+1.913f*sunLit)*(.828f+.396f*sin(2.1f*sec+seed));
  V color=water.light*(shine*sq(size/radius)*expf(-.045f*depth));
  int extent=int(2.54f*radius+1);
  for(int k=max(0,int(y)-extent);k<=min(H-1,int(y)+extent);k++)
   for(int i=max(0,int(x)-extent);i<=min(W-1,int(x)+extent);i++){
    int index=k*W+i;
    if(depth<depths[index])
     sensor.radiance[index]+=color*expf(-(sq(x-i-.5f)+sq(y-k-.5f))/sq(radius));
   }
 }
}
void take(float at,string view,float zoom){
 sec=at/30;frameNumber=int(at);
 lens.expose(view,zoom);
 buildWhale(sec);
 // Interpolate in world space before creating the triangles and shading
 // their normals. Restore the school clock for frame-local retiming.
 auto& current=schools[frameNumber];
 auto& next=schools[frameNumber+1];
 auto saved=current;
 for(size_t i=0;i<current.size();i++){
  current[i].p=lerp2(saved[i].p,next[i].p,fract(at));
  current[i].v=lerp2(saved[i].v,next[i].v,fract(at));
 }
 fishMesh();current.swap(saved);
 flux.update();
 water.scatterLight(lens,W,H);
 parallel(H,[&](int j){
  for(int i=0;i<W;i++){
   int index=j*W+i;
   Rng r(hash32(index+9463));
   float a=r(),b=r(),nearest=1.e20f;
   V rgb;
   for(int k=0;k<spp;k++){
    float u=fract(a+k*.754877666f),v=fract(b+k*.56984029f);
    float depth=0;
    V dir=lens.ray((i+u)/W,(j+v)/H);
    rgb+=water.radiance(lens.eye,dir,depth,(i+u)/W,(j+v)/H);
    nearest=min(nearest,depth);
   }
   depths[index]=nearest;
   sensor.radiance[index]=rgb/float(spp);
  }
 });
 marineSnow();
}
void develop(int steps){
 for(int k=0;k<W*H;k++)sensor.radiance[k]=frame[k]*(gain/steps);
 sensor.expose(.462f,.157f,.21f);
 parallel(H,[&](int y){
  for(int x=0;x<W;x++){
   int k=y*W+x;
   V col=sensor.radiance[k];
   float r2=sq((x+.5f)/W*2-1)+sq((y+.5f)/H*2-1);
   V tone=linearToFilm(col*(1.f-.132f*r2));
   float dither=(hash32(k+49321)&65535)/65536.f;
   auto encode=[dither](float f){return (unsigned char)min(255.f,sat((f-.31f)*1.061f+.31f)*255.f+dither);};
   pixels[k*3]=encode(tone.x);pixels[k*3+1]=encode(tone.y);pixels[k*3+2]=encode(tone.z);
  }
 });
}

int main(int argc,char** argv){
 if(argc!=15)return 2;
 W=atoi(argv[1]);H=W*9/16;
 int length=atoi(argv[2]);
 NTHREAD=atoi(argv[3]);spp=atoi(argv[4]);
 double start=atof(argv[5]),speed=atof(argv[6]);
 string view=argv[7],grade=argv[8];
 fishSeed=strtoul(argv[9],nullptr,10);
 float key=atof(argv[10]),zoom=atof(argv[11]);
 gain=exp2f(atof(argv[12]));
 int steps=atoi(argv[13]);noFish=atoi(argv[14])!=0;
 if(W<160||W>3840||W%32||length<1||length>720||NTHREAD<1||NTHREAD>64||spp<1||spp>128||
    steps<1||steps>8||!(start>=0&&speed>=.125f&&start+length*speed<=120.0001f&&zoom>=.6f&&zoom<=2.f))return 2;
 auto startTime=Clock::now();
 initnoise();
 if(noFish)schools.resize(156);
 else swim();
 sensor.size(W,H);depths.resize(W*H);pixels.resize(W*H*3);frame.resize(W*H);
 water.layout(grade,key);
 fprintf(stderr,"setup %.3fs, %zu fish in simulation\n",elapsed(startTime),schools[0].size());
 for(int n=0;n<length;n++){
  auto tick=Clock::now();
  fill(frame.begin(),frame.end(),V(0));
  for(int step=0;step<steps;step++){
   // Evaluate the shot clock in double precision, then round to a microtick
   // once. Equal shutter samples must agree across separately rendered cuts.
   double sub=.5+.46*((step+.5)/steps-.5);
   double at=round((start+(n+sub)*speed)*1.e6)/1.e6;
   take(float(at),view,zoom);
   for(int k=0;k<W*H;k++)frame[k]+=sensor.radiance[k];
  }
  develop(steps);
  if(fwrite(pixels.data(),1,pixels.size(),stdout)!=pixels.size()||fflush(stdout)!=0)return 3;
  if(n==0||n==length-1||n%10==9)
   fprintf(stderr,"frame %d/%d at %.4f s: %zu triangles, %.3fs\n",n+1,length,sec,whale.f.size()+shoal.f.size(),elapsed(tick));
 }
 return 0;
}
