#pragma once
// Timed collision avoidance on complete, swept paths. A fish sits inside a
// capsule along its instantaneous heading. The axes reach past the nose and
// behind the tail. Corrections to a narrow pass ease in over preceding poses,
// so individuals bank around neighbours rather than popping on collision.
namespace passage {
float sizeOf(const Minnow &q){
 return q.length*((q.group==1||q.group==4)?1.323f:q.group==0?1.136f*1.046f:1.136f);
}
struct Body {
 V back,axis;
 float radius,extent;
 Body(const Minnow &q){
  float a=sizeOf(q);V d=norm(q.v);
  back=d*(-.604f*a);axis=d*(.996f*a);radius=.221f*a;extent=.697f*a;
 }
};
V offset(V p,const Body &a,V q,const Body &b){
 // Closest points between finite oriented segments, including parallel pairs.
 V r=(p+a.back)-(q+b.back);V d=a.axis,e=b.axis;
 float aa=dot(d,d),bb=dot(d,e),cc=dot(e,e),dd=dot(d,r),ee=dot(e,r);
 float det=aa*cc-bb*bb;
 float s=det>1.e-7f?sat((bb*ee-cc*dd)/det):0.f;
 float t=sat((bb*s+ee)/cc);
 s=sat((bb*t-dd)/aa);
 return r+d*s-e*t;
}
void avoid(){
 int n=schools[0].size(),length=schools.size();
 // The head points into the bend as the body turns. Lead the centre line
 // only during the bank. Do not force the head to point along the drift.
 auto src=schools;
 for(int f=0;f<length;f++)for(int i=0;i<n;i++){
  auto& a=schools[f][i];
  if(a.group!=1&&a.group!=4)continue;
  V u=norm(src[min(f+1,length-1)][i].v);
  V d=norm(src[min(f+2,length-1)][i].v);
  a.v=norm(lerp2(u,d,.414f))*mag(src[f][i].v);
 }
 // Relax the direction into the deflected path and recompute body bounds.
 for(int round=0;round<4;round++){
 vector<vector<Body>> shapes(length);
 struct Neighbours{int a,b;};
 vector<vector<Neighbours>> pairs(length);
 for(int f=0;f<length;f++){
   for(auto&q:schools[f])shapes[f].emplace_back(q);
   for(int i=1;i<n;i++)for(int j=0;j<i;j++){
     auto delta=schools[f][i].p-schools[f][j].p;
     if(dot(delta,delta)<1.99f)pairs[f].push_back({i,j});
   }
 }
 constexpr int half=21;
 float w[half+1];for(int i=0;i<=half;i++)w[i]=gauss(i/7.16f);
 for(int iteration=0;iteration<21;iteration++){
  float worst=0;
  for(int k=0;k<length;k++){
   int f=(iteration&1)?length-1-k:k;
   auto& a=schools[f];auto& c=shapes[f];
   for(auto z:pairs[f]){
    int i=z.a,j=z.b; V delta=a[i].p-a[j].p;
    if(dot(delta,delta)>sq(c[i].extent+c[j].extent+.108f))continue;
    V diff=offset(a[i].p,c[i],a[j].p,c[j]);
    float h=mag(diff);
    float gap=c[i].radius+c[j].radius+.014f-h;
    if(gap<.000008f)continue;
    worst=max(worst,gap);
    V push=norm(h<.00007f?delta:diff)*(.418f*gap);
    for(int t=max(f-half,0);t<=min(f+half,length-1);t++){
     V d=push*w[abs(f-t)];
     schools[t][i].p+=d;
     schools[t][j].p-=d;
    }
   }
  }
  for(int f=0;f<length;f++)for(int i=0;i<n;i++){
   auto& p=schools[f][i].p;
   float floor=bottom(p.x,p.z,f/30.f)+.36f;
   if(p.y<floor)p.y=floor;
  }
  if(worst<.00008f)break;
 }
 if(round==3)break;
 // Account for a through-current. A turn has to remain continuous even
 // at the instant an animal changes from coasting to accelerating.
 vector<V> heading(length),wish(length);
 for(int i=0;i<n;i++){
  for(int f=0;f<length;f++){
   V u=norm(schools[f][i].v);
   int lo=max(f-2,0),hi=min(f+2,length-1);
   V drift=(schools[hi][i].p-schools[lo][i].p)*(30.f/(hi-lo));
   float near=smooth(.22f,-.73f,dot(u,drift))*smooth(.19f,.98f,mag(drift));
   heading[f]=u;
   wish[f]=norm(u+norm(drift)*(.69f*near));
  }
  for(int j=0;j<7;j++){
   for(int l=0;l<length;l++){
    int f=(j&1)?l:length-1-l;
    V a=heading[max(f-1,0)],b=heading[min(f+1,length-1)],mid=wish[f];
    V u=norm(mid*1.43f+a+b);
    for(V edge:{a,b}){
     float cosangle=dot(edge,u);
     if(cosangle<.942f)u=norm(edge*.942f+norm(u-edge*cosangle)*.3356f);
    }
    heading[f]=u;
   }
  }
  for(int f=0;f<length;f++)schools[f][i].v=heading[f]*mag(schools[f][i].v);
 }
 }
}
}
