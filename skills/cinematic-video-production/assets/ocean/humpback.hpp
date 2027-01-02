#pragma once
// Megaptera, authored here from longitudinal measurements and silhouette studies.
// World in m, y vertical, -Z closer to the viewer. Bending waves travel caudally.
struct Profile{
 float u,half,height,width,keel;
};
// u, upward radius, downward radius, half-breadth, dorsal axis offset
static const Profile frameLoft[]={
 {0,.028f,.035f,.042f,.15f},{.004f,.174f,.218f,.493f,.15f},
 {.014f,.319f,.455f,.803f,.18f},{.043f,.502f,.643f,1.068f,.19f},
 {.094f,.674f,.936f,1.218f,.185f},{.15f,.914f,1.171f,1.292f,.132f},
 {.207f,1.028f,1.327f,1.342f,.097f},{.257f,1.238f,1.493f,1.421f,.041f},
 {.318f,1.381f,1.639f,1.463f,.016f},{.387f,1.44f,1.703f,1.467f,.009f},
 {.457f,1.39f,1.616f,1.392f,-.064f},{.531f,1.294f,1.453f,1.257f,-.147f},
 {.591f,1.229f,1.242f,1.074f,-.162f},{.648f,1.178f,1.084f,.922f,-.111f},
 {.694f,1.048f,.932f,.784f,-.062f},{.742f,.868f,.844f,.621f,.003f},
 {.823f,.657f,.676f,.408f,.079f},{.898f,.528f,.551f,.278f,.102f},
 {.951f,.434f,.392f,.231f,.106f},{.978f,.344f,.303f,.279f,.112f},
 {1,.205f,.211f,.439f,.106f}};
float crSpline(float t,float a,float b,float c,float d){
 return b+.5f*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)));
}
Profile section(float u){
 constexpr int end=sizeof(frameLoft)/sizeof(Profile)-1;
 int i=0;while(i<end-1&&frameLoft[i+1].u<u)i++;
 auto &a=frameLoft[max(0,i-1)],&b=frameLoft[i],&c=frameLoft[i+1],&d=frameLoft[min(end,i+2)];
 float t=sat((u-b.u)/(c.u-b.u));
 return {u,crSpline(t,a.half,b.half,c.half,d.half),crSpline(t,a.height,b.height,c.height,d.height),
  crSpline(t,a.width,b.width,c.width,d.width),crSpline(t,a.keel,b.keel,c.keel,d.keel)};
}
float radius(float u){auto a=section(u);return max(a.width,a.height);}
float cx(float t){
 // Smooth impulse followed by drag. Not a constant-rate translation.
 float h=t-.67f;
 float gain=(log1pf(expf(h*4.4f))/4.4f-log1pf(expf((h-1.66f)*3.6f))/3.6f);
 return -6.46f+2.889f*t+.976f*gain-.074f*t*t+.431f*(1.f-smooth(.12f,1.571f,t));
}
float stroke(float u,float t){
 float q=t-.84f*u-.17f*u*u;
 return sinf(tau*(.248f*q+.009f*q*q)+.711f)*(1-.79f*smooth(1.53f,2.74f,q));
}
float sweep(float u,float t){
 return (.074f+.396f*u*u+.833f*u*u*u*u)*stroke(u,t)
   +.35f*gauss((u-.709f)*7.9f)*sinf(1.771f*t-2.25f*u+.363f);
}
V spine(float u,float t){
 float p=t-.98f*u;
 float flex=stroke(u,t);
 float x=cx(t)+8.37f-15.612f*u;
 x+=.322f*u*u*u*u*flex*flex;
 float y=13.016f+section(u).keel+.115f*sinf(1.04f*t-.819f)+sweep(u,t);
 float z=16.977f+(u-.54f)*1.11f-.384f*cosf(.91f*t-.8f)+.494f*u*u*sinf(p*1.237f-.5f)+.811f*smooth(.61f,1.f,u);
 return {x,y,z};
}
float roll(float u,float t){
 return -.19f-.121f*gauss((u-.26f)*3.7f)+.115f*sinf(t*1.193f-2.98f*u)+.516f*smooth(.61f,1,u);
}
float angleMouth(float u){
 return 1.521f-.284f*smooth(.027f,.172f,u)+.292f*smooth(.168f,.25f,u);
}
float grooves(float u,float a){return 74*a+5.74f*u+1.36f*sinf(a*2)-2.31f*sinf(tau*u*.88f)*sinf(a);}
V body(float u,float a,float t){
 auto s=section(u);float c=cosf(a),v=sinf(a);
 float head=smooth(.28f,.12f,u);
 float lip=acosf(clamp(c,-1.f,1.f))-angleMouth(u);
 float valley=(.052f*gauss(lip*22)-.039f*gauss((lip-.099f)*11))*smooth(.255f,.219f,u);
 float fold=smooth(-.025f,-.49f,c)*smooth(.652f,.393f,u)*smooth(0,.056f,u);
 float flutes=fold*(.018f*sinf(grooves(u,a))+.0081f*cosf(2*grooves(u,a)));
 float h=c>0?s.half:s.height;
 // Full pleated pouch under the anterior thorax. Noticeable from below
 // while the sections near the attachment and the tail remain unchanged.
 float thorax=smooth(.023f,.249f,u)*smooth(.741f,.441f,u);
 h*=1+thorax*(c>0?.027f:.089f);
 float y=c*h+flutes*c-valley*c;
 y+=.074f*gauss(v*6)*smooth(.251f,.067f,u)*smooth(.55f,.94f,c);
 y+=.068f*gauss((u-.622f)*26)*smooth(.76f,.99f,c);
 y+=.032f*gauss((u-.28f)*16)*smooth(.68f,.99f,c);
 float z=s.width*v*(1-.13f*c*head)+flutes*v-valley*v;
 float r=roll(u,t);
 float w=y*cosf(r)-z*sinf(r);
 return spine(u,t)+V(w*(sweep(min(1.f,u+.003f),t)-sweep(max(0.f,u-.003f),t))/.094f,w,z*cosf(r)+y*sinf(r));
}
// Convert sampled fin edges from the authorised design coordinates
// into a flexible wing at this whale's size. Chord profile is evaluated at
// curvilinear distance, after which a stroke- and roll-dependent twist is applied.
float curve(float u,const float *a,const float *b,int n){
 int i=0;while(i<n-2&&u>a[i+1])i++;
 float r=sat((u-a[i])/(a[i+1]-a[i]));
 return crSpline(r,b[max(0,i-1)],b[i],b[i+1],b[min(n-1,i+2)]);
}
float tubercles(float u){
 float height=0;
 for(float k:{.063f,.17f,.266f,.354f,.433f,.524f,.61f,.707f,.78f,.867f,.932f}){
  float w=.026f-.012f*k;height+=gauss((u-k)/w)*(.111f-.048f*k)*(.85f+.29f*sinf(k*59.3f));
 }
 return height;
}
V flipper(float side,float a,float u,float t){
 static const float stations[5]={0,.25,.5,.75,1},entry[5]={.295833,.323795,.350166,.3803,.46248},
 exitEdge[5]={.348333,.394279,.422009,.444277,.464583},vertical[5]={-.0325,-.049489,-.065156,-.076104,-.076667};
 float q=t-.61f*u-.24f*side;
 float effort=sinf(1.715f*q-.927f)*(.538f+.462f*smooth(3.1f,1.92f,q));
 float tilt=sinf(1.114f*t-.91f*u);
 float inner=curve(u,stations,entry,5),outer=curve(u,stations,exitEdge,5);
 float reach=17.3f*.278333f*u,axial=17.3f*((inner+outer)*.5f-.32208f);
 float sag=17.3f*(curve(u,stations,vertical,5)+.0325f);
 V p=body(.338f,side<0?-1.612f:2.006f,t);
 p+=norm(spine(.338f,t)-p)*.151f*(1-smooth(0,.192f,u));
 float mask=min(1.f,sqrtf(max(.00025f,1-u))*3.58f);
 float chord=max(.0f,outer-inner)*.5f*17.3f*(1-.037f*sinf(tau*u));
 float x=cosf(a)*chord+tubercles(u)*smooth(.2f,.98f,cosf(a));
 float h=sinf(a)*(.185f+.042f*sinf(pi*u))*(1-.727f*u)*mask;
 if(side<0){
  // Sweep the near blade backwards, with the trailing edge free to flex.
  float sweep=.957f+.067f*effort;
  float along=reach*sinf(sweep)+axial*cosf(sweep);
  float away=reach*cosf(sweep)-axial*sinf(sweep);
  V cen=V(-along*.941f,sag-.363f*reach+.241f*effort*u+.072f*sinf(tau*u)-.38f*smooth(.31f,.83f,u)*smooth(.437f,1.53f,t),-away-.089f*sinf(pi*u));
  // A small inward roll during the glide reveals the near blade's face.
  // At maximum extent the outer edge still clears the underside of the sea.
  float full=smooth(.416f,1.484f,t)*(1.f-.871f*smooth(2.32f,3.694f,t));
  float feather=smooth(.38f,1.0f,u);
  cen+=V(-.164f*feather,-.199f*full*feather,.786f*full*feather);
  // Turn the tip into the current while the body coasts. Do not
  // lower the outer blade during the end of the downstroke.
  cen+=V(-.387f,-.137f,.762f)*full*feather;
  V breadth=norm(V(.583f,-1.061f+.188f*effort+.164f*u,-.601f+.317f*u));
  V thickness=norm(cross(V(-4.81f,-2.27f,-.43f),breadth));
  return p+cen+breadth*x+thickness*h;
 }
 float angle=.364f+.132f*tilt;
 // The far pectoral feather turns independently of the near pectoral.
 angle-=.172f*smooth(.57f,1.73f,t)+.261f*smooth(1.958f,3.659f,t);
 float along=reach*sinf(angle)+axial*cosf(angle);
 float away=reach*cosf(angle)-axial*sinf(angle);
 V center=V(-along*.821f,sag-.154f*reach-.23f*u*effort+.147f*sinf(pi*u),away);
 V breadth=norm(V(.767f,.037f-.364f*u+.223f*tilt,.701f));
 return p+center+breadth*x+norm(cross(V(-3.4f,-1.36f,3.36f),breadth))*h;
}
V fluke(float side,float a,float u,float t){
 static const float stations[6]={0,.10,.25,.5,.75,1};
 static const float inner[6]={.88,.891506,.902331,.920036,.944554,.997333};
 static const float outer[6]={.9775,.999785,.994554,.986957,.989032,.9985};
 static const float curl[6]={0,.000076,.000688,.003631,.009609,.019167};
 float i=curve(u,stations,inner,6),o=curve(u,stations,outer,6);
 float root=.923f;
 float x=17.3f*(root-.5f*(i+o)+.5f*(o-i)*cosf(a));
 x-=.043f*sin(91.f*u)*smooth(.1f,-.7f,cosf(a))*(1-u*u);
 float span=17.3f*u*.186667f;
 float angle=.103f-.039f*sinf((t-.58f)*1.29f)-.022f*u;
 float pitch=clamp((stroke(1,t+.09f)-stroke(1,t-.09f))*1.012f,-.285f,.286f);
 float flex=.139f*sinf(pi*u)*sinf((t-.36f*u)*2.021f)+17.3f*curve(u,stations,curl,6)*.56f;
 float h=.168f*(1-.74f*u)*min(1.f,2.52f*sqrtf(max(.000001f,1-u)));
 // Modest yaw relative to the peduncle, compensating for its lateral
 // excursion. The root has no extra translation. Sweep and twist are tied
 // to stroke angle and the last 12 percent of the back.
 float yaw=.146f+.096f*sinf(t*1.34f-.68f);
 float y=side*span;
 float lag=stroke(.93f,t-.21f*u)-stroke(1,t);
 angle+=.048f*sinf(.27f+1.46f*t)-.083f*lag;
 x-=.173f*u+.118f*u*u;
 float fz=y*cosf(angle);
 float fy=y*sinf(angle)+x*(pitch-.112f*lag)+flex+sinf(a)*h;
 return spine(1,t)+V(x*cosf(yaw)-fz*sinf(yaw),fy,x*sinf(yaw)+fz*cosf(yaw));
}
#include "engraving.hpp"
void buildWhale(float t){
 whale.reset();if(noWhale)return;
 whale.patch(236,203,HIDE,1,[&](float v,float u){return body(u,v*tau,t);},true);
 Rng r(6440);
 for(float side:{-1.f,1.f}){
  whale.patch(52,128,TAIL,color(0x183641),[&](float v,float u){return fluke(side,v*tau,u,t);},true);
  whale.patch(44,146,FIN,1,[&](float v,float u){return flipper(side,v*tau,u,t);},true);
  for(int j=0;j<3;j++){
   for(int i=0;i<13;i++){
    float u=.012f+i*.0147f+r(-.0051f,.0051f);
    float a=side*(j==0?.418f:.951f+.818f*(j-1))+r(-.068f,.068f);
    V p=body(u,a,t);
    float size=r(.037f,.094f)*(1.2f-.51f*j*.5f);
    V outward=norm(p-spine(u,t));
    whale.pebble(p-outward*.20f*size,V(1.27f,.875f,1)*size,PEARL,color(j==0?0x1d3c4c:0x52747c),7);
    for(int l=0;l<(i+j)%4;l++){
     V d=norm(V(r(-1,1),r(-1,1),r(-1,1)))*r(.33f,.91f);
     whale.pebble(p+(outward*.46f+d)*size,V(.34f,.27f,.32f)*size,PEARL,color(0x9eb9b2),6);
    }
   }
  }
  for(int i=0;i<34;i++){
   float u=r(.04f,.94f),a=r(-.7f,.19f);
   V p=flipper(side,a,u,t);
   float size=r(.017f,.051f);
   whale.pebble(p,V(.92f,1.23f,1)*size,PEARL,color(i%3?0xb6cdbf:0x41606a),7);
  }
  // A shallow eye in the skin with a brow instead of a front-facing sphere.
  V eye=body(.241f,side*1.59f,t);
  V outward=norm(eye-spine(.241f,t));
  V up=norm(cross(outward,X))*side;
  // Sculpt the orbital ridge from the local skin frame instead of inflating
  // the eye. Highlights come from the moving surface above the animal.
  V axis=norm(cross(up,outward))*side;
  whale.patch(64,14,TAIL,color(0x244450),[&](float a,float v){
   float s=sin(a*tau),c=cosf(a*tau),sh=sin(pi*v);
   return eye+axis*(c*(.151f+.306f*v))+up*(s*(.106f+.175f*v)-.048f*c)
            +outward*(.074f*sh-.037f*v+.032f*s+.006f*sin(a*33.f));
  },true);
  whale.pebble(eye+outward*.025f,{.197f,.143f,.076f},TAIL,color(0x0b1f26),22);
  whale.pebble(eye+outward*.083f,{.146f,.108f,.074f},PUPIL,color(0x07100f),26);
  whale.pebble(eye+outward*.152f+up*.036f+X*.043f,.025f,PEARL,color(0xdce9d2),9);
  for(float sign:{-1.f,1.f}){
   whale.patch(7,25,TAIL,color(sign>0?0x1e424d:0x487079),[&](float v,float u){
    return eye+outward*(.065f+.026f*cosf(tau*v)-.051f*sq(2*u-1))+X*((u-.5f)*.472f)
      +up*(sign*(.021f+.095f*sinf(pi*u))+.024f*sinf(tau*v)-.025f*(u-.5f));
   },true);
  }
 }
 whale.patch(28,28,TAIL,color(0x0a2a38),[&](float v,float u){
  float z=cosf(tau*v);
  return body(.623f+u*.102f,.041f*sinf(tau*v),t)+V(-.322f*(z+.97f),(.48f*z+.44f)*.51f*powf(sat(sin(pi*pow(u,1.67f))),.71f),.03f*sinf(tau*v));
 },true);
 encrust(t);
 whale.commit(true);
}
