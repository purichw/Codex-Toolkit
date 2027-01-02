float sunrise(float f){return ease(126.,321.,f)*.82;}
float3 atmosphere(float3 d,float f){
 float h=max(0.,d.z+.012),am=sunrise(f);
 float sunD=distance(normalize(d.xy),normalize(sun().xy));
 float t=exp(-sunD*sunD*5.);
 float3 top=float3(.0037,.0095,.032)*mix(1.,3.2,am);
 float3 mid=mix(float3(.036,.091,.174),float3(.129,.265,.38),am);
 float3 base=mix(float3(.384,.189,.138),float3(1.62,.61,.231),am);
 float3 sky=mix(top,mid,exp(-h*11.));
 sky=mix(sky,base*(.37+t*.94),exp(-h*(22.-9.*am)));
 sky+=float3(1.,.46,.161)*(.17+am*3.1)*exp(-sunD*sunD*18.-h*31.);
 return sky;
}
float3 overhead(float3 d,float f){
 float3 sky=atmosphere(d,f);
 float am=sunrise(f),h=max(0.,d.z);
 float2 v=float2(atan2(d.x,d.y),asin(d.z));
 float2 p=v*float2(6.5,19.)+float2(.87-.0016*f,1.28);
 float w=fb(p*.7,5);
 float clouds=fb(p*1.72+w*2.,7);
 float q=ease(.385,.73,clouds*.62+.38*w);
 float lining=ease(.49,.575,clouds)*ease(.665,.56,clouds);
 float3 fluff=float3(.079,.061,.101)*(.32+am)+float3(.67,.22,.09)*(.14+.8*am)*exp(-h*12.)*(.33+lining);
 sky=mix(sky,fluff,.79*q*ease(.48,.09,h));
 float2 band=v*float2(3.7,6.1);band.y+=band.x*.48+.19;
 float gal=pulse(band.y-.75+.76*fb(band,5),.48)*ease(.016,.17,h);
 float gas=fb(band*4.6+w*1.7,7);
 sky+=float3(.095,.135,.20)*gal*ease(.25,.72,gas)*(1.-am);
 for(int i=0;i<3;i++){
  float sc=55.*pow(2.5,float(i));float2 x=v*sc;float2 j=floor(x);
  float a=hash(j+239.2),b=hash(j-12.71);
  float2 offset=(fract(x)-.12-.76*float2(a,b))/sc;
  float life=ease(10.+a*7.,-5.,f*.36);
  float st=hash(j+34.2);float br=(.08+1.66*pow(st,16.))*exp(-dot(offset,offset)*3300000.)*step(.51-.36*gal,st)*(.63+.37*sin(.09*f+32.*a));
  sky+=mix(float3(.63,.84,1.),float3(1.,.85,.64),a)*br*ease(.044,.18,h)*(life*.88+.032)*(1.-q)*(1.-am);
 }
 return sky;
}
fragment half4 sky(float4 pos [[position]],constant U& u [[buffer(1)]]){
 float2 uv=(pos.xy-float2(u.w,u.h)*.5)*float2(1,-1)/u.w;
 if(u.inspect>.5)return half4(.135,.187,.255,1.);
 return half4(half3(overhead(ray(uv,setup(u)),u.f)),1);
}
float3 mist(float3 col,float3 p,float3 eye,float f){
 float3 d=p-eye;float r=length(d);d/=r;
 float am=sunrise(f);float sunlit=pow(sat(dot(normalize(d.xy),normalize(sun().xy))),9.);
 float low=exp(-max(p.z,0.)*.081);
 float e=max(0.,r-59.)*(.00102+.00051*low);
 float3 fog=mix(float3(.047,.091,.168),float3(.125,.103,.141),am)*(.72+sunlit*.53);
 fog+=float3(.265,.105,.047)*am*sunlit*(.11+.61*low);
 float layer=.39+fb(p.xy*.011-float2(.0009*f,0),4);
 fog+=float3(.08,.069,.088)*low*layer*(.48+am)*(.42+sunlit);
 col=mix(col,fog,1.-exp(-e*layer));
 return mix(col,atmosphere(d,f)*.75,1.-exp(-max(0.,r-301.)*.0027));
}
float occlusion(float3 p,float3 n,depth2d<float> sm,bool macro){
 // Reversed depth. Offset in scene units. Keep fine relief for the close lens.
 float texel=(macro?56.:468.)/float(sm.get_width());
 float3 s=shade(p+n*(.79*texel),macro);
 if(any(abs(s.xy)>.994)||s.z<0.||s.z>1.)return 1.;
 constexpr sampler sp(coord::normalized,address::clamp_to_edge,filter::linear,compare_func::greater_equal);
 float2 a=.5+s.xy*float2(.5,-.5);
 float b=s.z+.00132*texel*.74;
 float t=.66/float(sm.get_width());
 float lt=sm.sample_compare(sp,a+float2(.33,1.)*t,b)
         +sm.sample_compare(sp,a+float2(1.,-.33)*t,b)
         +sm.sample_compare(sp,a+float2(-1.,.33)*t,b)
         +sm.sample_compare(sp,a+float2(-.33,-1.)*t,b);
 return mix(lt*.25,1.,ease(.87,.99,max(abs(s.x),abs(s.y))));
}
constant float3 GOLD=float3(1.,.392,.079);
constant float3 ICE=float3(.334,.751,1.);
float arrival(float3 p){return 156.+(35.-p.z)*.71+max(0.,length(p.xy)-13.)*.58;}
// One communicating network. A short pulse follows the graded routes, while
// the lamps stay on. Unconnected glowing cracks would suggest a lava field.
float3 flows(float3 p,float f,float path){
 float r=length(p.xy),beat=f-180.-max(0.,r-13.)*.56;
 float w=ease(.10,.92,path);
 float crest=pulse(beat-1.,6.);
 float streak=.81+.19*noise(p.xy*1.42);
 return GOLD*(w*w*(.335+1.03*crest)*streak*ease(-3.,4.,beat)
      + .225*crest*(.37+.41*w+.33*noise(p.xy*.365)));
}
float3 finalHaze(float3 col,float3 p,float3 eye,float f,float inspect){
 return inspect>.5?col:mist(col,p,eye,f);
}
float fadeDetail(float2 coord){
 return 1.-ease(.265,1.19,max(length(dfdx(coord)),length(dfdy(coord))));
}
fragment half4 surface(Vary o [[stage_in]],constant U& u [[buffer(1)]],depth2d<float> sh [[texture(0)]]){
 float3 p=o.p; Camera c=setup(u);
 float f=u.f, am=sunrise(f),seed=o.seed;
 float3 V=normalize(c.o-p),N=normalize(o.n);
 if(o.mat!=20.&&dot(N,V)<0.)N=-N;
 float dist=length(c.o-p);
 float3 L=sun(),moon=normalize(float3(-.76,-.31,.625));
 float mv=sat(dot(N,V)), nd=sat(dot(L,N));
 float3 skyT=mix(float3(.056,.126,.222),float3(.085,.13,.197),am);
 float3 key=mix(float3(.359,.241,.252),float3(1.65,.755,.36),am);
 float3 fill=float3(.124,.288,.523)*(1.-.49*am);
 float3 col=0.;float3 lp=lensPos(f);float3 pos=lp-p;
 float att=1./(1.+dot(pos,pos)*.044);
 float catchF=ease(58.,76.,f)*(1.-ease(111.,134.,f));
 float fire=ease(111,141,f);
 float3 lightCol=ICE*(catchF*.91+6.*pulse(f-77.,4.))+GOLD*(fire*.69+3.7*pulse(f-139.,6.));
 float3 light=lightCol*att*(.12+sat(dot(N,normalize(pos))));
 float ao=1.;
 float3 albedo=0.;
 float shine=0.;
 float rough=.3;
 float shadow=occlusion(p,N,sh,u.frame>=84.&&u.frame<145.);
 float t=f-arrival(p);
 float wave=ease(128,150,f)*pulse(t,5.);
 float awake=ease(-3,6,t);
 float3 R=reflect(-V,N);
 bool materialView=u.inspect>.5;
 if(materialView){
  skyT=float3(.215,.243,.276); fill=float3(.372,.389,.407);
  key=float3(1.27,1.19,1.065);light=lightCol=float3(0.);
  wave=awake=0.;
 }
 if(u.inspect>1.5&&o.mat<30.){
  float exposure=(.18+.15*N.z+.72*nd*shadow+.185*sat(dot(moon,N)));
  float access=o.mat==20.?o.aux.y:1.;
  return half4(half3(float3(.48,.47,.44)*exposure*access),1.);
 }
 if(o.mat==30.){
  float3 wing=normalize(cross(dfdx(p),dfdy(p)));
  float rim=pow(sat(abs(dot(wing,L))),6.);
  float3 plumage=float3(.007,.009,.014)+.021*rim+GOLD*.075*rim*rim;
  return half4(half3(mist(plumage,p,c.o,f)),1.);
 }
 if(o.mat>30.){
  if(materialView)discard_fragment();
  float bead=dot(o.aux.xy,o.aux.xy);
  if(bead>.83)discard_fragment();
  float3 pearl=o.mat==31.?float3(1.,.56,.124):mix(ICE,float3(1.,.679,.277),ease(98.,130.,f));
  return half4(half3(pearl*o.aux.z*exp(-bead*1.87)*(o.mat==31.?2.16:3.95)),1.);
 }
 if(o.mat==20.){
  float2 q=p.xy+p.z*float2(.24,.141);
  float2 wind=float2(1.95*p.x-3.48*p.y,p.y*.21);
  float fault=fb(q*.057,4);
  float strata=p.z*.697+1.33*fault+.55*fb(q*.18,3)+.29*sin(.065*q.x+.041*q.y);
  float rock=sat(o.aux.x+.66*ease(.83,.41,N.z));
  float ripple=sin(tau*wind.x+fb(p.xy*.73,3)*5.)*fadeDetail(wind);
  float sand=fb(q*.34,4);
  float stone=fb(float2((p.x+.73*p.y)*.47+.66*fault,strata*1.24),4);
  float wear=fb(q*1.38+float2(1.,.29)*strata,3);
  float mineral=fb(float2(q.x*.51+q.y*.91,strata*.23)+fault,4);
  float2 fracture=sin(q*1.64+mineral*4.3+strata*.316);
  float salt=ease(.38,.81,wear)*(1.-rock);
  float grainGate=fadeDetail(q*1.37);
  N=normalize(N+float3(fracture,(wear-.5)*.73)*grainGate*(.044+.215*rock));
  nd=sat(dot(L,N));
  float seam=pulse(fract(strata)-.5,.049)*fadeDetail(float2(0,strata));
  float layers=.054*sin(strata*5.6)+.076*noise(float2(floor(strata+.5),27.));
  float path=o.aux.z;
  float3 cliff=mix(float3(.216,.091,.093),float3(.51,.266,.175),sat(.52*stone+layers+.283*noise(q*.079)+.4*mineral-.111));
  float3 dune=mix(float3(.367,.21,.098),float3(.837,.531,.294),sand)*(.83+.089*ripple+.229*wear+.073*salt);
  albedo=mix(dune,cliff*(.29+.69*stone-.27*seam+.59*mineral),rock);
  albedo=mix(albedo,float3(.71,.442,.203)*(.77+.29*sand+.09*wear),sat(path*1.51));
  ao=o.aux.y*(.69+.31*sat(N.z+.21));
  ao*=mix(1.,.55,ease(27.,14.,length(p.xy)));
  float3 lit=skyT*(.29+N.z*.36)+fill*sat(dot(moon,N))*.58;
  lit+=key*(.21+.79*nd)*nd*shadow*(.83+.33*am);
  col=albedo*lit*ao*(.91+.17*noise(q*3.));
  col+=GOLD*(awake*.068+wave*.194)*ease(31.,16.,length(p.xy))*(.39+sand)*ao;
  if(!materialView){
   col+=float3(.082,.029,.009)*(.28+am)*(.19+fault)*ease(.11,.83,N.z)*ao*(1.-rock);
   col+=flows(p,f,path)*(.38+.62*sat(N.z))*(1.-rock*.64);
   col+=GOLD*.016*ease(.05,.65,path);
  }
  return half4(half3(finalHaze(col,p,c.o,f,u.inspect)),1.);
 }
 // Stable bind coordinates. Brushing follows the manufactured part as it turns.
 float3 bind=o.rest;
 float2 st=float2(bind.x*.713+bind.y*.91,bind.z-.131*bind.x+.13*bind.y);
 float scuff=fb(st*3.7,4);
 float dirt=fb(st*.42,4);
 float fine=fadeDetail(st*83.);
 float grain=mix(.5,noise(st*83.),fine);
 float material=o.mat;
 float3 emitted=0.;
 if(material==0.||material==4.||material==13.||material==15.){
  bool house=material==15.;
  bool foot=material==13.;
  float mottling=hash(float2(seed,38.));
  float3 sandstone=material==4.?float3(.755,.587,.346):float3(.513,.323,.191);
  if(house) sandstone=mix(float3(.36,.139,.069),float3(.76,.561,.374),mottling);
  if(foot) sandstone=float3(.129,.066,.047);
  float row=p.z*(house?1.94:1.421)+.043*scuff;
  float2 joints=float2((p.x*.531+p.y*.47)+.53*fmod(floor(row),2.),row);
  float2 line=abs(fract(joints)-.5);
  float grout=max(ease(.458,.499,line.y),ease(.471,.499,line.x))*(1.-abs(N.z))*fadeDetail(joints);
  float bleach=hash(floor(joints))*fadeDetail(joints);
  float access=sat(1.-.51*grout-.29*pulse(p.z-25.83,.21)-.34*pulse(p.z-31.65,.27));
  albedo=sandstone*(.467+.44*scuff+.32*dirt+.085*grain+.15*bleach);
  ao=(.66+.34*dirt)*access;
  if(length(p.xy)<19.7)ao*=.42+.58*ease(9.,17.,p.z);
  shine=foot?.019:.047;rough=.68;
 }else if(material==14.){
  float group=hash(float2(floor(seed),121.));
  float change=hash(float2(seed,14.2));
  float relay=ease(-2.,6.,t-group*10.-change*3.);
  float occupancy=.017+.98*step(.235,change);
  float3 lamp=mix(float3(1.,.258,.053),float3(1.,.706,.342),group);
  albedo=float3(.027,.052,.063);
  emitted=lamp*occupancy*(.039+.197*step(.76,group)+relay*(.44+change*2.3)+1.24*pulse(t-4.,3.8));
  shine=.12;rough=.31;
 }else if(material==18.){
  albedo=mix(float3(.122,.072,.063),float3(.521,.269,.131),seed)*(.37+.64*scuff+.46*dirt);
  shine=.029; rough=.63;ao=.81;
 }else if(material==19.){
  albedo=mix(float3(.114,.081,.036),float3(.401,.313,.099),o.aux.y);
  ao=.32+.47*o.aux.y;
  if(!materialView)emitted=GOLD*(.012+.054*awake)*o.aux.y;
 }else if(material==16.||material==17.){
  albedo=material==16.?mix(float3(.51,.11,.021),float3(.093,.227,.236),hash(float2(seed,12.))):float3(.041,.155,.077);
  ao=.69+.27*dirt;
  if(material==17.)emitted=float3(.124,.105,.021)*sat(dot(-L,N))*(.18+.36*am);
 }else if(material==1.||material==2.||material==3.||material==12.){
  bool brass=material==1.||material==12.;
  albedo=brass?float3(.61,.265,.067):(material==2.?float3(.027,.117,.128):float3(.071,.038,.024));
  if(material==12.){
   float rim=ease(.071,.003,o.aux.y)+ease(.932,1.,o.aux.y);
   albedo*=.29+.74*rim;emitted=GOLD*rim*ease(105.,131.,f)*1.96;
  }
  float oxide=ease(.556,.773,dirt+.27*(scuff-.5));
  if(brass)albedo=mix(albedo,float3(.053,.153,.135),oxide*.8);
  float spin=length(bind.xy);
  float ring=spin+bind.z*.328;
  float brush=sin(277.*ring+1.43*scuff)*fadeDetail(float2(49.*ring,0.));
  albedo*=(.528+.62*dirt+.219*grain+.097*brush);
  if(material==2.){
   float panel=fb(float2(atan2(bind.x,bind.y)*8.,bind.z*.49),3);
   albedo*=.57+.84*panel+.22*scuff;
  }
  if(brass && length(o.local.xy)<4.4 && o.local.z>13.){
   float r=length(o.local.xy);
   float angle=atan2(bind.y,bind.x);
   float g1=abs(fract(96.*angle/tau+.5)-.5);
   float mark=ease(.05,.018,g1)*ease(.031,.009,abs(r-3.14));
   float line=pulse(r-3.13,.009)+pulse(r-3.165,.008)+pulse(r-2.766,.013);
   albedo*=1.-.72*sat(mark+line);
  }
  shine=(brass?.916:(material==2.?.47:.665))*(1.-.43*oxide);
  rough=(brass?.17:.285)*(.44+.86*scuff+.19*grain)+.167*oxide;
  rough=clamp(rough+.029*brush,.091,.61);
  ao*=.69+.27*scuff+.11*dirt;
 }else if(material==6.||material==7.||material==10.){
  albedo=float3(.021,.046,.056);shine=.13;
  if(material==10.)emitted=mix(ICE,GOLD,ease(109.,135.,f))*(.018+1.35*ease(76.+fmod(seed,27.),90.+fmod(seed,27.),f));
  else{
   float hf=hash(float2(seed,floor(length(p.xy)*.25)));
   float l=ease(hf*7.-1.,hf*7.+4.,t);
   bool inner=length(p.xy)<20.;
   emitted=(material==7.?GOLD:float3(1.,.534,.162))*(l*(.67+1.076*hf)+wave*2.1);
   if(inner)emitted+=GOLD*(material==6.?.074:.041)*(.57+.81*hf);
  }
 }else if(material==8.){
  float2 v=o.local.xy;float rho=length(v), a=atan2(v.y,v.x);
  float clouds=fb(rot(v,.008*f)*2.3,6);
  float charges=ease(81.,126.,f);
  float rb=2.52*ease(68.,102.,f);
  float glint=pulse(rho-rb,.122)*pulse(f-88.,14.)*4.;
  float sw=sin(23.*rho+4.*a+clouds*7.+f*.245);
  float3 gem=mix(ICE,GOLD,ease(107.,134.,f));
  // Coated glass. Keep the room reflection independent of the image inside it.
  float rim=.043+.957*pow(1.-mv,5.);
  float3 reflected=atmosphere(R,f)*(.32+rim);
  float arcLens=pulse(rho-2.276,.034)+.24*pulse(rho-2.185,.016);
  float crescent=pow(sat(cos(a-.56)+.093),5.);
  float caustic=pulse(length(v-float2(.18,-.17))-2.11,.023);
  float3 coating=mix(float3(.051,.282,.436),float3(.527,.238,.582),sat(.35+R.y*.6));
  float glancing=pow(sat(dot(R,normalize(float3(-.93,.39,.16)))),85.);
  col=reflected+float3(.0039,.021,.046)*(.18+clouds);
  col+=coating*(.12*rim+.16*glancing+arcLens*(.052+crescent)*.87+caustic*.085);
  if(materialView)return half4(half3(col+.05*rim),1.);
  col+=gem*(.017+glint+.093*sw*sw*clouds+pow(sat(rho*.413),5.)*.235);
  col+=gem*(.111+.205*charges+2.45*pulse(f-136.,8.))*exp(-rho*rho*(1.13-.71*charges));
  col+=gem*(3.9+6.*charges)*pulse(rho,.132+.15*charges);
  float spiral=2.*a+6.51*rho+clouds*1.51+f*.138;
  float dust=pow(.5+.5*cos(spiral),4.)*(.07+pow(noise(v*48.),7.)*3.);
  float crest=ease(.02,.31,rho)*ease(2.44,1.21,rho);
  float limbus=pulse(rho-2.26,.043)+.35*pulse(rho-2.12,.014);
  float arc=sat(cos(a+1.91-.021*f));
  col+=gem*(dust*crest*.85+limbus*arc*arc*.73);
  col+=float3(1.,.62,.16)*arc*pulse(rho-1.92,.044)*(.17+.24*sw*sw);
  return half4(half3(finalHaze(col,p,c.o,f,u.inspect)),1.);
 }else if(material==9.){
  float trim=ease(.14,.08,o.aux.x)+ease(.91,.984,o.aux.y)+ease(.08,.016,o.aux.y);
  float weave=.47+.53*sat(sin(o.aux.x*11.-f*.141+o.aux.y));
  albedo=mix(float3(.723,.064,.013),float3(.87,.368,.021),sat(trim))*(.42+.62*weave);
  emitted=float3(.106,.015,.004)*(.21+.79*weave)*sat(dot(-L,N));
 }
 float3 skyLight=skyT*(.46+.33*N.z)+fill*sat(dot(N,moon))*.59;
 if(material==0.||material==13.||material==15.||material==4.){
  skyLight+=GOLD*awake*.08*(.47+.53*scuff)*sat(1.-N.z);
 }
 float3 direct=key*shadow*nd;
 col=(skyLight+direct+light+GOLD*(.46*wave+.032*awake))*albedo*ao*(1.-shine*.77);
 float refl=pow(1.-mv,4.);
 float3 metalColor=mix(float3(.13),albedo+float3(.29,.131,.047),shine);
 float3 env=atmosphere(float3(R.xy,abs(R.z)*.71),f)*(.5+.5*sat(R.z*11.+.74));
 float edge=sat(.4+R.x*.5);
 env+=float3(.172,.393,.664)*exp(-sq((R.z-.13)/.198))*(1.-edge);
 env+=float3(1.,.436,.11)*1.93*exp(-sq((R.z+.214)/.064))*(.18+edge);
 float window=exp(-sq((R.z-.359)/(.041+rough*.53)));
 env+=float3(.69,.847,1.)*window*sat(1.-abs(R.x-.61)*1.86)*1.79;
 float negativeFill=sat(.36+.64*ease(-.4,.31,R.z-.15*R.x));
 env*=negativeFill*(1.46-rough);
 // The sky and a slim window in the machinery bay make specular motion visible.
 float slot=exp(-sq((R.x+.241)/(.043+.42*rough)))*ease(-.23,.37,R.z);
 env+=float3(.64,.79,1.023)*(.061+.73*slot);
 if(material==1.||material==12.)env+=float3(.249,.171,.113)*(.34+.54*sat(N.z)+slot);
 float lobe=2./(rough*rough);
 float3 reflection=key*pow(sat(dot(R,L)),lobe)*shadow+fill*pow(sat(dot(R,moon)),lobe);
 reflection+=lightCol*att*pow(sat(dot(R,normalize(pos))),lobe*.27);
 col+=mix(metalColor,float3(.83),refl*.73)*shine*(env*(.79+refl*.41)+reflection*(.044*lobe+.52))*ao;
 if(material==1.&&p.z>33.9&&length(p-ORIGIN)<12.46){
  float dt=f-139.-(46.-p.z)*1.46;
  emitted+=GOLD*(pulse(dt-2.,4.)*1.86+.088*ease(-5.,5.,dt));
 }
 if(!materialView)col+=emitted;
 return half4(half3(finalHaze(col,p,c.o,f,u.inspect)),1.);
}
