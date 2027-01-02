#pragma once
// Integrate the radiance footprint of the taking lens and mild halation from
// nearby highlights. The filter has no spatial transforms or temporal input.
struct FilmGate{
 vector<V> radiance,halo,wrap,tmp;
 int cols,rows;
 void size(int w,int h){
  cols=w;rows=h;radiance.resize(cols*rows);
 }
 void axisFilter(const vector<V>& from,vector<V>& dest,float sigma,bool down){
  int n=min(cols>1920?176:88,int(2.931f*sigma)+1);
  float w[177]={};float sum=0;
  for(int j=0;j<=n;j++){w[j]=expf(-.5f*sq(float(j)/sigma));sum+=(j>0?2:1)*w[j];}
  for(int j=0;j<=n;j++)w[j]/=sum;
  dest.resize(radiance.size());
  int stride=down?cols:1;
  parallel(rows,[&](int y){
   for(int x=0;x<cols;x++){
    int k=y*cols+x;
    V c=from[k]*w[0];
    int a=down?y:x,b=down?rows-y-1:cols-x-1;
    for(int j=1;j<=n;j++)
     c+=(from[k-stride*min(a,j)]+from[k+stride*min(b,j)])*w[j];
    dest[k]=c;
   }
  });
 }
 void blur(vector<V>& data,float sigma){
  axisFilter(data,tmp,sigma,false);axisFilter(tmp,data,sigma,true);
 }
 void expose(float soft,float diffuse,float amber){
  float gate=cols/1024.f;
  halo.resize(radiance.size());
  for(int j=0;j<(int)radiance.size();j++){
   V c=radiance[j];float e=luma(c);
   halo[j]=c*smooth(.24f,1.89f,e)*min(1.f,5.33f/max(e,.001f));
  }
  blur(radiance,soft*gate);
  blur(halo,3.023f*gate);
  wrap=halo;blur(wrap,13.44f*gate);
  for(int j=0;j<(int)radiance.size();j++){
   V c=halo[j]*.493f+wrap[j]*V(.817f+amber*.21f,.66f,.653f-amber*.13f);
   radiance[j]=radiance[j]*(1-.37f*diffuse)+c*diffuse;
  }
 }
} sensor;
