float3 flare(float2 x,float power,float3 color,float size){
 x/=size;
 float r=length(x);
 float light=12.*exp(-r*995.)+.49*exp(-r*130.)+.043*exp(-r*21.);
 float2 a=rot(x,.045);
 light+=exp(-abs(a.y)*4800.-abs(a.x)*30.)*.82+exp(-abs(a.x)*4000.-abs(a.y)*57.)*.57;
 float2 b=rot(a,.785);light+=.37*exp(-min(abs(b.y),abs(b.x))*3100.-r*82.);
 light+=.19*exp(-abs(x.y)*690.-abs(x.x)*10.);
 return color*power*light;
}
kernel void lens(texture2d<float,access::read> img [[texture(0)]],depth2d<float,access::sample> depth [[texture(1)]],texture2d<float,access::read_write> acc [[texture(2)]],constant U& u [[buffer(0)]],uint2 g [[thread_position_in_grid]]){
 Camera c=setup(u);
 float2 uv=(float2(g)+.5-float2(u.w,u.h)*.5)*float2(1.,-1.)/u.w;
 float2 anchor=screen(lensPos(u.f),c);
 float2 rel=uv-anchor;
 float3 col=img.read(g).rgb;
 float f=u.f;
 if(u.inspect>.5){
  float4 base=float4(min(float3(26.),col),1.);
  if(u.iter>0.)base=mix(acc.read(g),base,u.weight);
  acc.write(base,g);return;
 }
 if(u.frame<84.){
  float2 z=normalize(screen(lensPos(u.f)+axis(55.),c)-anchor);
  float len=.315+.00033*f;
  float2 goal=anchor+z*len;
  float2 x=uv-goal;
  float p=dot(x,-z),q=dot(x,float2(z.y,-z.x));
  float star=(1.2+3.7*pulse(f-42.,7.)+.36*sin(f*.174))*(1.-ease(48.,76.,f));
  col+=flare(x,star,ICE,1.32);
  float h=len*mix(.013,1.,pow(sat((f-43.)/33.),1.31));
  float a=sat(p/len);
  float spread=.00061+(.0004+.0017*a)*(.84+.33*sin(90.*p+.43*f));
  float beam=pulse(q,spread)*4.9+.276*pulse(q,spread*6.)+.105*pulse(q,spread*18.);
  float filament=.6*pulse(q-.0038*sin(a*17.-f*.39)*sin(a*pi),.00057);
  float mask=ease(-.007,.004,p)*ease(h+.004,h-.008,p)*ease(41.,48.,f);
  col+=ICE*(beam+filament)*mask*(1.-.17*noise(float2(p*290.-2.*f,q*150.)))*(.28+.72*pulse(p-h,.076));
  col+=flare(x+z*h,ease(41.,48.,f)*(1.-ease(75.,84.,f))*1.75,ICE,1.37);
 }
 if(u.frame>=84.&&u.frame<145.){
  float2 proj=normalize(screen(lensPos(u.f)+axis(55.),c)-anchor);
  float l=dot(rel,proj);
  float q=length(rel-l*proj);
  col+=ICE*(.14*pulse(q,.031)+.97*pulse(q,.0026))*(1.-ease(84.,102.,f))*ease(-.062,.009,l);
  col+=flare(rel,.32+pulse(f-87.,6.)*1.28+1.78*pulse(f-135.,6.),mix(ICE,GOLD,ease(109.,131.,f)),2.1);
 }
 if(u.frame<84.||u.frame>=145.){
  col+=flare(rel,6.*pulse(f-78.,4.)+1.51*ease(75.,84.,f)*(1.-ease(84.,90.,f)),ICE,1.3);
  col+=flare(rel,(2.+2.6*pulse(f-141.,12.))*ease(130.,142.,f),GOLD,.964);
 }
 float4 finalColor=float4(min(float3(26.),col),1.);
 if(u.iter>0.)finalColor=mix(acc.read(g),finalColor,u.weight);
 acc.write(finalColor,g);
}
constexpr sampler linearS(coord::normalized,address::clamp_to_edge,filter::linear);
kernel void downsample(texture2d<float> a [[texture(0)]],texture2d<float,access::write> b [[texture(1)]],constant U& u [[buffer(0)]],uint2 g [[thread_position_in_grid]]){
 float2 dp=1./float2(b.get_width(),b.get_height());
 float2 p=(float2(g)+.5)*dp;
 float4 y=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
 y+=a.sample(linearS,p+float2(i,j)*dp*.676)*(i==0?.5:.25)*(j==0?.5:.25);}
 b.write(y,g);
}
float3 tone(float3 v){
 float3 x=max(v-.0015,float3(0.));
 float3 y=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);
 return pow(saturate(y),float3(.454545));
}
kernel void resolve(array<texture2d<float>,8> py [[texture(0)]],device uchar4 *out [[buffer(1)]],constant U& u [[buffer(0)]],uint2 g [[thread_position_in_grid]]){
 float2 p=(float2(g)+.5)/float2(u.w,u.h);
 float2 offset=(p-.5)*.00045*dot(p-.5,p-.5)*3.;
 if(u.inspect>.5)offset=0.;
 float3 v=py[0].sample(linearS,p).rgb;
 v.r=py[0].sample(linearS,p+offset).r;v.b=py[0].sample(linearS,p-offset).b;
 float3 glow=0.;
 for(int l=1;l<8;l++){
  float3 a=py[l].sample(linearS,p).rgb;
  glow+=max(float3(0),a-.031)*(.040+.019*float(l))+.005*a;
 }
 float m=length((p-.5)*float2(1.,.829));
 v=u.inspect>.5?v:(v*.886+glow*.27)*(1.15-.97*m*m);
 float3 color=tone(v);
 color=color*float3(.975,.969,.971)+float3(.008,.014,.027);
 float g0=hash(float2(g)+(u.locked>.5?u.f:u.frame)*6.71);
 if(u.inspect<.5)color+=(g0-.5)*.013;
 out[g.y*int(u.w)+g.x]=uchar4(uchar3(saturate(color.bgr)*255.+.5),255);
}
