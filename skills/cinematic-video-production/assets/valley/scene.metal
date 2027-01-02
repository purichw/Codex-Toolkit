#include <metal_stdlib>
using namespace metal;
struct U{float w,h,frame,f,cam,dx,dy,weight,iter,lx,ly,level,inspect,locked;};
struct Vertex{packed_float3 p,n;float mat,seed,group; packed_float3 aux;};
struct Vary{float4 position [[position]]; float3 p,n;float mat [[flat]];float seed [[flat]];float3 aux,local,rest;};
constant float pi=3.14159265;
constant float tau=6.2831853;
float sq(float x){return x*x;}
float sat(float x){return saturate(x);}
float ease(float a,float b,float x){float t=sat((x-a)/(b-a));return t*t*(3-2*t);}
float pulse(float u,float w){return exp(-sq(u/w));}
float2 rot(float2 v,float a){float s=sin(a),c=cos(a);return float2(c*v.x-s*v.y,s*v.x+c*v.y);}
float hash(float2 p){
 float3 p3=fract(p.xyx*float3(.1031,.1030,.0973));
 p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);
}
float noise(float2 p){
 float2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+float2(1,0)),f.x),mix(hash(i+float2(0,1)),hash(i+1),f.x),f.y);
}
float fb(float2 p,int oct=5){
 float v=0.,a=.51;
 for(int i=0;i<oct;i++){v+=a*noise(p);p=float2(1.6*p.x+1.23*p.y,1.6*p.y-1.23*p.x)+17.65;a*=.5;}
 return v;
}
float3 axis(float f){float el=.404+.069*ease(-18,52,f);return float3(normalize(float2(-.82,-.31))*cos(el),sin(el));}
float3 optical(float3 p,float f){
 float3 w=axis(f);float3 r=normalize(cross(float3(0,0,1),w));return r*p.x+cross(w,r)*p.y+w*p.z;
}
constant float3 ORIGIN=float3(0,0,34);
float3 lensPos(float f){return ORIGIN+axis(f)*16.54;}
float3 sun(){return normalize(float3(.27,.89,.315));}
struct Camera{float3 o,F,R,T;float2 shift;float focal;};
Camera setup(constant U& u){
 float f=u.cam;
 float3 target=lensPos(f);
 float az,el,r,ap;
 Camera c;
 if(u.frame<84){
  float t=f/84.;az=-.098+.267*t;el=-.008-.058*t;r=115.-30*t;ap=.033;
  c.shift=mix(float2(.098,-.044),float2(.053,-.024),t);
  c.focal=.967+.025*t;
 }else if(u.frame<145){
  float t=(f-84.)/61.,a=1.-pow(max(0.,1.-t),1.57);az=.324+.774*a;el=-.205-.18*a;
  r=14.9-3.05*a+.89*t*t;ap=.058;c.shift=float2(.055-.067*a,.012+.003*a);
  c.focal=.694-.076*t;
 }else{
  float t=sat((f-145.)/155.),a=t*t*(3.-2.*t),q=.53*a+.47*t;az=.562-.617*(1.-pow(1.-t,1.65));r=81.+177.*q;
  el=.021+.192*(1.-pow(1.-t,1.66));target=mix(float3(-4,0,36.2),float3(-8,0,18.2),.5*a+.5*t);ap=.034;
  c.shift=float2(.021-.067*q,.008-.018*q);c.focal=.898-.183*(1.-pow(1.-t,2.));
 }
 c.F=float3(sin(az)*cos(el),cos(az)*cos(el),-sin(el));c.R=float3(cos(az),-sin(az),0.);
 c.T=cross(c.R,c.F);
 float2 a=float2(u.lx,u.ly)*ap;
 c.o=target-r*c.F+c.R*a.x+c.T*a.y;
 c.shift+=a*(c.focal/r)+float2(u.dx,u.dy)/u.w;return c;
}
float2 screen(float3 p,Camera c){
 float3 d=p-c.o;
 return float2(dot(c.R,d),dot(c.T,d))*(c.focal/max(.001,dot(c.F,d)))+c.shift;
}
float3 ray(float2 uv,Camera c){float2 a=(uv-c.shift)/c.focal;return normalize(c.F+a.x*c.R+a.y*c.T);}
float4 clip(float3 p,Camera c,constant U& u){
 float3 d=p-c.o;float z=dot(c.F,d);
 float2 xy=float2(dot(c.R,d),dot(c.T,d))*c.focal+c.shift*z;
 return float4(2.*xy*float2(1.,u.w/u.h),.24,z);
}
float3 shade(float3 p,bool macro){
 float3 L=sun(),x=normalize(cross(L,float3(0,0,1))),y=cross(x,L);
 p-=float3(0,0,20.);
 return float3(dot(p,x)/(macro?28.:234.),dot(p,y)/(macro?32.:134.),.5+dot(p,L)*.00132);
}
Vary model(Vertex v,constant U& u){
 float3 p=v.p,n=v.n;float g=v.group,seed=v.seed;float3 aux=v.aux;float f=u.f;
 Vary o; o.rest=float3(v.p);
 if(g>0.&&g<5.){
  float a=0.,engage=ease(75,131,f),latch=ease(100,138,f);
  if(g==2.){a=engage*1.46+latch*.219;p.z+=.87*engage-.48*latch;}
  if(g==3.){a=-1.37*ease(83,127,f);p.z+=.56*engage;}
  if(g==4.){
   float op=ease(80,107,f),close=ease(108,133,f);
   float r=mix(1.204,2.445,op)-2.37*close+1.5*ease(136,166,f);
   p.xy=normalize(p.xy)*mix(r,2.49,aux.x);a=-op*1.03+1.42*close;
  }
  p.xy=rot(p.xy,a);n.xy=rot(n.xy,a);
  o.local=p;p=ORIGIN+optical(p,f);n=optical(n,f);
 }else{
  if(g==5.){
   float gust=sin(p.x*.135+p.y*.037-f*.138)+.47*sin(f*.225-seed);
   p+=float3(.145,.076,.097)*aux.x*gust;
  }
  if(g==6.){
   float x=aux.x,y=aux.y,a=x*7.-f*.139+seed*3.;
   p.y+=x*(sin(a)*.55+.16*cos(a*2.+y));p.z+=.55*x*sin(a*.59+.6*y)+x*.13*cos(1.7*a);n=normalize(float3(-x*.72*cos(a),1.,x*.3));
  }
  if(g==7.){
   float a=hash(float2(seed,21.9)),b=hash(float2(seed,.63)),e=hash(float2(seed,7.8));
   bool nearF=aux.x==2.;
   float t=(nearF&&u.locked<.5?mix(u.frame,f,.709):f)-(nearF?215.:191.)-(nearF?2.4:0.23)*seed-7.*a;
   float angle=.39*sin(.083*t+seed)+.08;
   float phase=seed*12.26+t*(.491+b*.091);
   float cycle=sin(.126*t+13.*a);
   float flap=(.52+.36*cycle)*(nearF?1.-.91*ease(277.,296.,f):1.);
   float span=abs(p.x);
   if(aux.y>.5){
    float wing=.19+flap*sin(phase);
    float forearm=wing+.64*flap*sin(phase-2.02)-.27;
    p.z+=min(span,.39)*sin(wing)+max(0.,span-.39)*sin(forearm);
    p.x=sign(p.x)*(min(.39,span)*cos(wing)+max(0.,span-.39)*cos(forearm));
    p.y+=max(0.,span-.52)*cos(phase)*flap*.096;
   }
   p.xz=rot(p.xz,angle);
   p.yz=rot(p.yz,.21+.56*ease(54.,8.,t));
   p.xy=rot(p.xy,aux.x==1.?.49:-.77);
   float3 path;
   if(nearF){
    path=float3(-99.+1.24*t+18.*b,-122.-.573*t-24.*e,7.+.899*t+7.*a-5.32*ease(55.,85.,t));
    p*=1.94+.72*e;
   }else{
    float signF=aux.x==0.?1.:-1.;
    path=float3(signF*(34.+.41*t+11.*sin(.042*t+b*.71)+23.*a),-16.+.52*t+38.*b,3.+t*(.624+.1*a)+10.*e+5.*sin(.027*t+5.*a));
    if(aux.x==1.){path.x-=14.;path.y+=12.;path.z-=9.;}
    p*=1.12+.82*b;
   }
   path+=float3(sin(.073*t+seed)*1.61,cos(.094*t+seed)*1.28,sin(.073*t+12.*a)*1.53-.26*sin(phase));
   p+=path;if(t<0.)p.z=-30.;
  }
  if(g==8.){
   Camera cam=setup(u);
   float3 j=p;
   float radius=0.,power=0.;
   if(v.mat==31.){
    float r=21.+164.*j.y,phase=tau*j.x;float tick=f-181.-(r-13.)*.56-j.z*24.;
    float wind=hash(float2(11.,seed));
    float life=max(0.,tick);
    float2 d=float2(cos(phase),sin(phase));
    p=float3(d*(r+1.45*sin(seed+life*.05)),1.+.02*life+(.04+wind*.41)*life);
    p.x+=life*.11+.9*cos(.081*life+seed);
    p.y+=life*.028;
    radius=(.067+.139*pow(wind,3.))*(.52+.48*j.z);
    power=ease(-2.,11.,tick)*(.148+.852*sq(.5+.5*cos(f*.142+seed)))*ease(92.,62.,tick);
   }else{
    float angle=tau*j.y;
    float start=75.+59.*j.x;
    float elapsed=max(0.,f-start);
    float r=2.72+1.54*j.z+elapsed*(.026+.166*hash(float2(seed,2.)));
    angle+=elapsed*.024;
    p=ORIGIN+optical(float3(r*cos(angle),r*sin(angle),15.12+3.2*j.z+elapsed*.102),f)+float3(.064*elapsed,0.,.0013*elapsed*elapsed);
    radius=(.0054+.0123*j.z)*(.27+hash(float2(1.,seed)));
    power=.83*ease(0.,4.,elapsed)*ease(24.,6.,elapsed)*(.52+.48*sin(.19*f+seed))*(1.-ease(137.,156.,f));
   }
   aux.z=power;
   p+=(cam.R*aux.x+cam.T*aux.y)*radius*1.4;
   if(power<.019)p.z=-30.;
  }
  o.local=p;
 }
 o.p=p;o.n=n;o.seed=seed;o.mat=v.mat;o.aux=aux;return o;
}
vertex float4 shadeVertex(uint id [[vertex_id]],device const Vertex* v [[buffer(0)]],constant U& u [[buffer(1)]]){
 Vary o=model(v[id],u);return float4(shade(o.p,u.frame>=84.&&u.frame<145.),1);
}
vertex Vary moveVertex(uint id [[vertex_id]],device const Vertex* v [[buffer(0)]],constant U& u [[buffer(1)]]){
 Vary o=model(v[id],u);o.position=clip(o.p,setup(u),u);return o;
}
vertex float4 horizonVertex(uint id [[vertex_id]]){
 return float4((id==1)?3.:-1.,(id==2)?3.:-1.,.0000001,1.);
}
