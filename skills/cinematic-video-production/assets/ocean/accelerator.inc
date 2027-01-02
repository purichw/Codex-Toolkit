// One local BVH per mesh. Rebuild from the current topology so that rendering
// a single frame does not depend on any previously traced camera frames.
 struct Box {
  V lo=1e20f,hi=-1e20f;
  void grow(V p){
   lo={min(p.x,lo.x),min(p.y,lo.y),min(p.z,lo.z)};
   hi={max(p.x,hi.x),max(p.y,hi.y),max(p.z,hi.z)};
  }
  bool meets(V p,V inv,float limit)const{
   V a=(lo-p)*inv,b=(hi-p)*inv;
   float near=max(.0002f,max(min(a.x,b.x),max(min(a.y,b.y),min(a.z,b.z))));
   float far=min(limit,min(max(a.x,b.x),min(max(a.y,b.y),max(a.z,b.z))));
   return near<=far;
  }
 };
 struct Node{
  Box box;
  unsigned left=0,right=0,base=0,count=0;
  int axis=0;
 };
 vector<Node> nodes;
 vector<unsigned> order;
 vector<V> centroids;
 static float pick(V a,int axis){return axis==0?a.x:axis==1?a.y:a.z;}
 unsigned branch(unsigned begin,unsigned end,int depth){
  const auto k=unsigned(nodes.size());
  nodes.emplace_back();
  Box bounds,centers;
  for(unsigned i=begin;i<end;i++){
   auto& t=f[order[i]];
   centers.grow(centroids[order[i]]);
   bounds.grow(v[t.a].p);bounds.grow(v[t.b].p);bounds.grow(v[t.c].p);
  }
  bounds.lo-=V(.00002f);bounds.hi+=V(.00002f);
  nodes[k].box=bounds;
  if(end-begin<=7||depth>=42){
   nodes[k].base=begin;nodes[k].count=end-begin;
   return k;
  }
  V span=centers.hi-centers.lo;
  int axis=span.x>max(span.y,span.z)?0:span.y>span.z?1:2;
  float pivot=pick(centers.hi+centers.lo,axis)*.5f;
  unsigned middle=unsigned(partition(order.begin()+begin,order.begin()+end,
   [&](unsigned n){return pick(centroids[n],axis)<pivot;})-order.begin());
  if(middle==begin||middle==end)middle=begin+(end-begin)/2;
  unsigned left=branch(begin,middle,depth+1),right=branch(middle,end,depth+1);
  nodes[k].left=left;nodes[k].right=right;nodes[k].axis=axis;
  return k;
 }
 void commit(bool){
  if(f.empty())return;
  order.resize(f.size());centroids.resize(f.size());
  iota(order.begin(),order.end(),0u);
  nodes.reserve(f.size()/2+16);
  for(size_t i=0;i<f.size();i++){
   auto&t=f[i];centroids[i]=(v[t.a].p+v[t.b].p+v[t.c].p)/3;
  }
  branch(0,unsigned(f.size()),0);
 }
 bool hit(V p,V d,Hit& h,bool any=false)const{
  if(nodes.empty())return false;
  auto inverse=[](float x){return abs(x)>1.e-10f?1.f/x:copysignf(1.e10f,x);};
  V inv(inverse(d.x),inverse(d.y),inverse(d.z));
  unsigned stack[48]={0};int used=1;
  float uu=0,vv=0;
  const Face* closest=nullptr;
  while(used){
   auto &n=nodes[stack[--used]];
   if(!n.box.meets(p,inv,h.t))continue;
   if(n.count==0){
    bool forward=pick(d,n.axis)>0;
    stack[used++]=forward?n.right:n.left;
    stack[used++]=forward?n.left:n.right;
    continue;
   }
   for(unsigned i=n.base;i<n.base+n.count;i++){
    const auto &t=f[order[i]];
    V a=v[t.a].p,e1=v[t.b].p-a,e2=v[t.c].p-a;
    V r=cross(d,e2);
    float det=dot(e1,r);
    if(abs(det)<1.e-12f)continue;
    V s=p-a;
    float u=dot(s,r)/det;
    if(u<-.00001f||u>1.00001f)continue;
    V q=cross(s,e1);
    float w=dot(d,q)/det;
    if(w<-.00001f||u+w>1.00001f)continue;
    float length=dot(e2,q)/det;
    if(length<=.0002f||length>=h.t)continue;
    if(any)return true;
    h.t=length;uu=u;vv=w;closest=&t;
   }
  }
  if(!closest)return false;
  auto &t=*closest;auto &a=v[t.a],&b=v[t.b],&c=v[t.c];
  float base=1-uu-vv;
  h.p=p+d*h.t;h.g=norm(cross(b.p-a.p,c.p-a.p));h.n=norm(a.n*base+b.n*uu+c.n*vv);
  if(dot(h.n,d)>0)h.n=-h.n;
  if(dot(h.g,d)>0)h.g=-h.g;
  h.u=a.u*base+b.u*uu+c.u*vv;
  h.v=a.v*base+b.v*uu+c.v*vv;
  h.type=t.type;h.albedo=t.albedo;
  return true;
 }
 bool occludes(V p,V d,float far)const{
  Hit h;h.t=far;return hit(p,d,h,true);
 }
