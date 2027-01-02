#pragma once
#include "optics.hpp"
// The floor is a soft movement boundary for the schools. The upper boundary drives irradiance.
float swell(float x,float z,float t){
 return .115f*sinf(.73f*x+.43f*z-2.66f*t)+.060f*sinf(1.13f*z-.34f*x-3.1f*t)
       +.036f*sinf(1.82f*x+.91f*z+4.32f*t)+.021f*sinf(3.1f*z+.565f*x+5.53f*t);
}
float upper(float x,float z,float time){return 18.31f+1.05f*swell(x,z,time);}
float bottom(float x,float z,float time){
 float r=max(z-18.4f,0.f);
 return 8.96f+.051f*r*r+.0023f*x*x+.38f*swell(x*.71f,z*.64f,time*.66f);
}
#include "humpback.hpp"
struct Minnow{V p,v,home;float length,phase,onset,bin;int group;
 float departure=0;
};
vector<vector<Minnow>> schools;
#include "passage.hpp"
void swim(int frames=120){
 // A shared horizon beyond the descending camera guarantees the same
 // banking trajectory and specular return in all camera passes.
 frames=max(frames,156);
 Rng r(fishSeed);vector<Minnow> now;
 for(int k=0;k<5;k++){
  int n=k==0?94:k==1?48:k==2?91:k==3?58:32;
  V center=k==0?V(-10.2f,11.17f,22.75f):k==1?V(6.91f,10.03f,17.6f):
    k==2?V(14.35f,11.83f,22.85f):k==3?V(-11.42f,9.47f,11.41f):V(2.32f,10.23f,19.1f);
  for(int j=0;j<n;j++){
   V home=center+V((r()+r()-1)*6.2f,r(-.63f,.6f),r(-1.07f,1.12f));
   home.y+=.28f*sinf(home.x+1.1f*k);
   int s=(k==0||k==3)?1:-1;
   now.push_back({home,V(s*r(.72f,1.45f),r(-.15f,.15f),0),home,r(.194f,.479f),r(0,tau),
     (.02f+.163f*k+.29f*sat((home.x-2)/11)+r(-.1f,.12f)),r()>.57f?1.f:-1.f,k});
  }
 }
 // Social separation, alignment, cohesion and a swept obstacle in the same world.
 for(int f=-30;f<frames;f++){
  float t=max(0.f,f/30.f);auto next=now;
  // Sample both blades ahead of the school to anticipate the swept volume,
  // including dynamic changes of rake and the wing-tip displacement.
  array<V,34> blade;
  for(int q=0;q<34;q++){
   float u=(q%17)*.0625f,side=q<17?-1.f:1.f;
   blade[q]=(flipper(side,0,u,t+.126f)+flipper(side,pi,u,t+.126f))*.5f;
  }
  for(int i=0;i<(int)now.size();i++){
   auto&a=now[i];V sep=0,vel=0,mid=0;int count=0;
   for(int j=0;j<(int)now.size();j++)if(i!=j){
    V delta=a.p-now[j].p;float dd=dot(delta,delta);
    if(dd<1.56f){count++;vel+=now[j].v;mid+=now[j].p;if(dd<.237f)sep+=delta*(.32f/(dd+.007f));}
   }
   float when=a.onset;
   float part=smooth(when,when+.72f,t)*(1-smooth(2.16f+when*.44f,3.09f+when*.38f,t));
   float dir=(a.group==0||a.group==3)?1:-1;
   // Cohesion after the pressure pulse. A group swims around the far shoulder
   // in an arc; the lower group divides in depth, choosing individual lanes.
   float swish=.484f*t+.506f*a.home.x-.65f*a.group;
   float swing=(a.group==0||a.group==2)?.91f:.39f;
   V track=a.home+X*(dir*t*1.22f)+Z*(.632f*sinf(1.787f*t+.28f*a.home.x+1.4f*a.group));
   float eddy=1.73f*t+.507f*a.home.x+.46f*float(a.group);
   float funnel=sin(eddy)*.58f+sin(swish)*.47f;
   float triangle=a.group==2?smooth(.912f,2.43f,t)*(1-smooth(2.83f,3.91f,t)):part;
   float respond=triangle*(.718f+.19f*sinf(.34f*a.home.x+a.phase));
   track+=V(.42f*cosf(t+a.phase)+sin(swish)*.69f*part,
      .229f*sinf(2.17f*t+a.phase)+swing*funnel+respond*(a.bin>0?.949f:-.574f)
      +part*(a.group==2||a.group==0||a.group==3?1.13f:.206f)*smooth(-.42f,.92f,sinf(a.home.x*.66f+.72f*t)),
      respond*a.bin*(a.group==1||a.group==4?.92f:1.68f));
   // A turn propagates along the bank, closest animals first. Each member
   // keeps its own depth, scatter and lag. The near shoal does not move as one.
   float local=(a.home.x-(a.group==0?-10.2f:a.group==2?14.35f:a.group==3?-11.42f:3.f));
   float reachAt=(a.group==0?.021f:a.group==3?.159f:a.group==4?.591f:a.group==1?.893f:1.163f);
   float t0=reachAt+sat((dir*local+3.2f)/6.4f)*.469f+.035f*sinf(a.phase);
   next[i].departure=t0;
   float avoid=smooth(t0,t0+.503f,t)*(1-smooth(t0+1.14f,t0+2.06f,t));
   float arc=(a.group==0||a.group==2||a.group==3)?1.12f:.268f;
   float side=sinf(local*.496f+1.413f*a.group+.28f*sinf(a.phase));
   track.y+=arc*avoid*(.747f+1.157f*side);
   track.x+=dir*avoid*(.731f+.383f*side);
   track.z+=dir*.512f*avoid;
   // A pressure front reaches the small school nearest the far blade.
   // Each animal takes one of two routes. The group on the inside darts
   // through the wake under the whale. The outside group banks towards
   // open water, then turns to follow the falling pressure behind it.
   float burst=0,pass=0,lead=0;
   if(a.group==1||a.group==4){
    float reach=.47f+.102f*(a.home.x+1.1f)+.074f*(a.home.z-18.f)-.044f*sinf(a.phase);
    float response=sat(.62f*gauss((a.home.x-3.245f)/5.146f)+.28f+.117f*cosf(a.phase));
    pass=tanhf(1.22f*(a.home.x-4.07f-.48f*(a.home.z-18.08f)+.521f*sinf(a.phase+1.7f)));
    next[i].departure=reach;
    lead=smooth(reach,reach+.518f,t);
    float trail=smooth(2.074f+.058f*a.home.x,3.226f+.057f*a.home.x,t);
    burst=response*lead*(1.f-trail);
    float arcShift=sin(.832f*a.home.x+.27f*a.phase+2.675f*t);
    track.x+=burst*(-1.21f+5.046f*pass);
    track.y+=burst*(.339f*pass+.506f*arcShift+.138f*sinf(a.phase));
    track.z+=burst*(pass>0?-1.322f:.68f);
   }
   if(a.group==3)track.y+=.227f*(1-smooth(-1,1.88f,t))-.23f*part;
   V force=sep*1.15f+(track-a.p)*3.8f+(V(dir,0,0)-a.v)*1.45f;
   if(count)force+=(vel/count-a.v)*.89f+(mid/count-a.p)*.48f;
   float u=clamp((cx(t)+8.37f-a.p.x)/15.612f,0.f,1.f);
   V del=a.p-spine(u,t);float d=mag(del);
   float free=d-radius(u);
   if(free<1.77f)force+=norm(del)*(6.8f*(1.77f-free));
   if(abs(a.p.x-cx(t))<6.f){
    for(int q=0;q<34;q++){
     V d=a.p-blade[q];float d2=dot(d,d);
     if(d2<4.f){
      float comfort=1.86f-sq((q%17)*.0625f)*.47f;
      force+=norm(d)*(3.9f*max(0.f,comfort-sqrtf(d2)));
     }
    }
   }
   if(a.group==1||a.group==4){
    force.x+=burst*(1.17f*pass-.813f);
    force.z-=burst*.71f;
    // Lateral line response. Turn earlier near the advancing tip. An
    // animal already behind it trails the wake instead of turning again.
    V delta=a.p-blade[32];
    float h=3.34f-mag(delta);
    if(h>0)force+=norm(delta)*((.62f+burst)*h*2.574f);
   }
   V v=a.v+force/30;
   v.y=clamp(v.y,-1.67f,1.69f);
   if(a.group==0||a.group==3||a.group==2)v.y=clamp(a.v.y+force.y/30.f,-2.02f,2.095f);
   float cruise=3.55f+.768f*burst;
   if(mag(v)>cruise)v=norm(v)*cruise;
   V p=a.p+v/30;
   if(free<.45f)p+=norm(del)*(.45f-free);
   if(a.group==0||a.group==2){
    p.z=23.40f+.96f*tanhf((p.z-23.40f)*1.18f);v.z*=.89f;
   }else if(a.group==3){
    p.z=11.41f+.819f*tanhf((p.z-11.41f)*1.02f);v.z*=.91f;
   }else{
    p.z=18.15f+1.27f*tanhf((p.z-18.15f)*.94f);v.z*=.93f;
    float ceil=10.478f+.385f*sinf(p.x*.72f+t*.93f)+.128f*sinf(a.phase);
    if(p.y>ceil){p.y=ceil;v.y=min(-.02f,v.y);}
   }
   float bed=bottom(p.x,p.z,t)+.36f;
   if(p.y<bed){p.y=bed;v.y=abs(v.y)*.33f;}
   next[i].p=p;next[i].v=v;
  }
  if(f>=0){
   auto draw=next;
   for(size_t i=0;i<draw.size();i++){
    int dir=(draw[i].group==0||draw[i].group==3)?1:-1;
    // Keep swimming heading distinct from short evasive translations.
    V prev=f>0?schools[f-1][i].v:V(dir*.95f,.019f,.081f);
    if(draw[i].group==4||draw[i].group==1){
     // Keep the heading of the preceding frame through a coast, and
     // let the nose lead through a turn instead of flipping 180 degrees.
     V desired=draw[i].v+X*(dir*.168f);
     float g=mag(desired);
     V turn=norm(prev)*.781f+norm(desired)*.219f;
     draw[i].v=norm(turn)*max(.414f,g);
    }else
    draw[i].v=lerp2(prev,draw[i].v+X*(dir*.648f),.143f);
   }
   schools.push_back(draw);
  }
  now=next;
 }
 passage::avoid();
}
// The shoal is facing into the current. Changes of heading expose the
// reflective side of each fish in succession. The glint is a designed
// cue keyed to that individual's turn onset, pitch, and rate of change.
V silverTurn(const Minnow&q){
 const auto id=&q-schools[frameNumber].data();
 float a=max(0.f,sec*30-5),b=min(float(schools.size()-1),sec*30+5);
 auto direction=[&](float at){
  int i=int(at),j=min(i+1,int(schools.size())-1);
  return norm(lerp2(schools[i][id].v,schools[j][id].v,fract(at)));
 };
 V prev=direction(a),next=direction(b);
 float rate=mag(next-prev)*(30.f/(b-a));
 float up=sat(fabsf(next.y)*.83f+fabsf(next.z)*.59f);
 float edge=smooth(.16f,1.21f,rate)*(.441f+.55f*up);
 float bank=gauss((sec-q.departure-.462f-.074f*cosf(q.phase))/.216f);
 float catchLight=.247f*edge+bank*(.389f+.509f*up+.266f*edge);
 return V(rate,catchLight*(.76f+.24f*cosf(q.phase)),up);
}
void fishMesh(){
 shoal.reset();if(noFish)return;
 for(auto&q:schools[frameNumber]){
  V d=norm(q.v),u=norm(cross(Z,d)),b=cross(d,u);
  float a=q.length;
  if(q.group==0||q.group==2||q.group==3) a*=1.136f;
  V p=q.p;
  float flash=.449f+.733f*sq(cosf(q.phase+sec*3.2f))+1.53f*powf(sat(.5f+.5f*cosf(sec*5.34f+.81f*q.p.x+q.phase*.21f)),6);
  V turn=silverTurn(q);
  const bool central=q.group==1||q.group==4;
  // Dark backs and silver flanks. The entire fish rolls, including the
  // fork in the tail. The phase advances from the gill towards the tail.
  // The animals immediately below the shoulder are the longer size class.
  a*=central?1.323f:q.group==0?1.046f:1.f;
  float rate=(16.7f+2.81f*cosf(1.61f*q.phase)+4.53f*sat(mag(q.v)*.32f));
  float cycle=q.phase*2.3f+(16.15f+2.27f*cosf(1.37f*q.phase))*sec
    +.48f*sin(.16f*rate*sec+q.phase*.49f);
  float roll=.113f*sinf(cycle*.51f)+.487f*sinf(q.phase+sec*3.781f)*turn.y;
  V up=u*cosf(roll)+b*sinf(roll),across=b*cosf(roll)-u*sinf(roll);
  float glint=.69f+.268f*flash+.41f*turn.y+.073f*cosf(q.phase);
  V flank=(central?V(.649f,.74f,.71f):V(.459f,.62f,.611f))*glint
    +V(1.41f,1.18f,.83f)*turn.y*(.55f+1.039f*flash);
  auto path=[&](float y){
   float beat=.0913f*y*y*sinf(cycle-3.75f*y);
   return p+d*(a*(.389f-y*.758f))+across*(a*beat)+up*(a*.016f*sin(y*pi));
  };
  shoal.patch(8,9,FISH,flank,[&](float x,float y){
    float rad=powf(max(.0f,sinf(pi*powf(y,.835f))),.803f)*a*(1.166f-.431f*y);
    return path(y)+up*(.119f*rad*cosf(tau*x))+across*(.074f*rad*sinf(tau*x));
  },true);
  V root=path(.839f),notch=path(1.123f);
  for(float sign:{-1.f,1.f}){
   V edge=path(1.29f)+up*(a*.132f*sign);
   V joint=path(.879f)+up*(a*.037f*sign);
   shoal.facet(root,joint,edge,FISH,flank*.532f);
   shoal.facet(root,edge,notch,FISH,flank*.781f);
  }
  V ridge=path(.52f)+up*(a*.082f);
  shoal.facet(ridge+d*(a*.112f),ridge-d*(a*.076f),ridge+up*(a*.087f)-d*(a*.027f),FISH,flank*.394f);
 }
 shoal.commit(true);
}
