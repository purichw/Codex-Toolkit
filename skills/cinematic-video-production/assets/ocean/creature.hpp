#pragma once
// Material response sampled in body UVs, with caustics in metres.
V shadeAnimal(Hit h,V ray){
 V rgb(0);
 if(h.type!=SKY){
  V p=h.p,n=h.n;
  float light=sat(dot(n,sun)),rim=powf(sat(1+dot(n,ray)),2.8f);
  float strength=flux.get(p);
  float grain=fb(p.x*1.92f+.63f*p.z-sec*.51f,p.z*2.41f+.121f*p.x-.36f*sec);
  strength=clamp(.72f*strength+.047f+.21f*flux.get(p+V(.057f,0,-.089f))+.72f*(grain-.48f),.19f,2.61f);
  float flakes=fb(h.v*91.6f+h.u*11.2f,h.u*71.2f+h.v*11.3f);
  V albedo=h.albedo;
  if(h.type==HIDE){
   float b=h.u*tau,w=h.v;
   float rad=cosf(b);
   float pale=smooth(-.13f,-.59f,rad+(flakes-.5f)*.35f-.072f*smooth(.3f,.1f,w));
   float pleats=smooth(.719f,.29f,w)*smooth(-.1f,-.59f,rad);
   float corrugation=.701f+.313f*sinf(grooves(w,b))+.079f*sinf(2*grooves(w,b));
   float spots=smooth(.615f,.88f,fb(w*97,b*13))*smooth(.893f,.22f,w)*.63f*sat(.4f+rad);
   V dorsal=lerp2(color(0x05192d),color(0x294658),.79f*flakes);
   float freckles=smooth(.63f,.89f,fb(w*284+5*h.u,b*54))*.71f*smooth(.4f,.2f,w);
   dorsal+=V(.26f,.29f,.31f)*freckles;
   albedo=lerp2(dorsal,color(0xb8cab8)*(.72f+.51f*flakes),pale*.97f);
   albedo=lerp2(albedo,color(0xd5ddd0),spots)*lerp2(1.f,corrugation,pleats);
   albedo=patina(albedo,w,b,flakes);
   float fold=min(b,tau-b)-angleMouth(w);
   albedo=lerp2(albedo,color(0xbcd5cb),smooth(.222f,.187f,w)*gauss((fold-.106f)*12));
   albedo=lerp2(albedo,color(0x010712),smooth(.23f,.207f,w)*gauss(fold*15.f));
  }else if(h.type==FIN){
   float r=fb(h.v*17,h.u*12+h.v*17);
   float skin=fb(h.u*19+h.v*8,h.v*41+h.u*9);
   float edge=abs(cosf(h.u*tau));
   float markings=smooth(.346f,.622f,r+.133f*h.v-.115f*smooth(.21f,.01f,h.v));
   albedo=lerp2(color(0x19404f),color(0xbbcbb8),markings)*(.54f+.56f*skin+.076f*edge);
   if(h.v<.26f)albedo=lerp2(color(0x274655),albedo,smooth(.012f,.26f,h.v));
  }else if(h.type==TAIL&&p.x<cx(sec)-6.3f){
   float lace=fb(h.u*11,h.v*16);
   albedo=lerp2(color(0x082336),color(0x6c877f),smooth(.511f,.896f,lace)*.709f);

  }
  strength=clamp(.41f*strength+.27f+1.39f*(grain-.466f)+.261f*flux.get(p+V(.37f*grain,0,.39f-grain)),.29f,2.44f);
  float oc=whale.occludes(p+h.g*.004f,sun,14.f)?.12f:1;
  float fres=powf(sat(dot(reflect(ray,n),sun)),11);
  rgb=albedo*(V(.114f,.327f,.393f)*(.88f+.28f*n.y)+V(.48f,1.11f,1.15f)*(light*oc*(.091f+1.53f*powf(strength,2.47f))))
     +V(.33f,.796f,.84f)*((.387f*rim+.232f*fres)*(.26f+.74f*strength)*(.15f+oc*.85f));
  if(h.type==HIDE){
   float angular=abs(min(tau*(1-h.u),tau*h.u)-1.594f);
   float well=gauss((h.v-.241f)*32.f)*gauss(angular*4.91f);
   float brow=gauss((h.v-.246f)*24.f)*gauss((min(tau*(1-h.u),tau*h.u)-1.394f)*16.4f);
   rgb=rgb*(1-.573f*well)+V(.026f,.126f,.149f)*brow*(.57f+.49f*grain);
  }
  if(h.type==FIN)rgb=rgb*(.51f+.29f*flakes)+albedo*V(.074f,.285f,.223f)*(.11f+.38f*strength);
  if(h.type==PEARL)rgb+=albedo*V(.13f,.31f,.31f)*(.19f+.61f*strength);
  if(h.type==FISH)rgb=albedo*(.203f+1.144f*light+.69f*fres)*(.45f+.62f*strength);
  if(h.type==PUPIL||h.type==LINE)rgb=albedo*.18f+V(.028f,.091f,.127f)*fres+V(.18f,.37f,.42f)*powf(sat(1+dot(n,ray)),5);
  // Cool skylight from the broken return surface. Wet ridges and the
  // mandibular edge catch a rim as the body rolls. Pattern coordinates
  // are fixed to the skin while the caustic field follows the upper sea.
  if(h.type==HIDE||h.type==FIN||h.type==TAIL||h.type==PEARL){
   float side=sat(dot(n,norm(V(.483f,.029f,-.953f))));
   float fresnel=powf(sat(1+dot(n,ray)),4.16f);
   float stripe=powf(sat(dot(reflect(ray,n),norm(V(.42f,.689f,-.4f)))),8.24f);
   float caustic=smooth(.51f,1.44f,strength)*(.36f+.64f*flakes);
   float shine=sat(.071f+.53f*stripe+.37f*fresnel);
   rgb+=albedo*V(.127f,.247f,.246f)*(.281f+side*.59f+caustic*.539f);
   rgb+=V(.108f,.585f,.697f)*((.053f+caustic*.75f)*shine);
  }
  if(h.type==FIN){
   float w=smooth(.21f,.771f,h.v);
   float patches=smooth(.33f,.692f,.624f*fb(4.7f*h.u+3.2f*h.v,18.2f*h.v)+.356f*flakes);
   float light=powf(sat(dot(n,norm(V(.24f,.55f,-.72f))))+.01f,2.f);
   rgb+=V(.143f,.38f,.402f)*(.192f+.77f*patches)*(.53f+1.053f*light)*(.34f+.611f*w);
  }
  if(h.type==FISH){
   // Brief, travelling banks of specular scales as each outer group rolls.
   float ripple=fb(p.x*.671f-sec*.47f,p.y*.537f+.113f*sec);
   float glint=powf(sat(dot(reflect(ray,n),norm(V(.314f,.836f,.212f)))),5.52f);
   float flick=gauss((p.y-10.9f-.894f*sin(.592f*p.x-2.29f*sec))/.693f);
   float lateral=abs(dot(n,ray));
   float silver=smooth(.12f,.88f,lateral)*(.36f+.64f*sat(1.24f-2.18f*abs(n.y)));
   float gill=smooth(.112f,.238f,h.v)*smooth(.411f,.274f,h.v);
   float dorsal=smooth(-.12f,.39f,n.y);
   V scales=V(.594f,.654f,.74f)*(.98f-.513f*dorsal)
        +V(.57f,.503f,.431f)*(silver*(.64f+gill*.237f));
   rgb=rgb*scales*V(.934f,1.037f,1.111f)*(.626f+.492f*flick)
      +V(.821f,1.07f,1.233f)*glint*1.587f*(.21f+ripple)
      +albedo*V(.52f,.539f,.505f)*(.106f+.649f*silver);
  }
  if(h.type==PUPIL){
   float cornea=powf(sat(dot(reflect(ray,n),norm(V(.411f,.82f,-.921f)))),13.5f);
   rgb=rgb*.42f+V(1.07f,2.18f,1.94f)*cornea;
  }
  if(h.type==HIDE){
   float b=tau*h.u,w=h.v;
   float under=smooth(.18f,-.41f,cosf(b));
   float pleat=smooth(.69f,.36f,w)*under;
   float side=smooth(.15f,.79f,1-abs(cosf(b)));
   float mottled=fb(37.21f*w+1.71f*sinf(b*3.6f),2.17f*b+3.7f*grain);
   {
    float groove=grooves(w,b);
    float flecks=fb(363.17f*w+2.15f*sinf(b*7.31f),39.07f*b+1.3f*sinf(131.4f*w));
    float underjaw=smooth(.284f,.081f,w)*smooth(.93f,1.43f,min(b,tau-b));
    float scratch=smooth(.687f,.847f,flecks)*sat(.321f+1.41f*underjaw);
    rgb*=.806f+.317f*flecks+.172f*pleat*sinf(groove+.32f);
    rgb+=V(.524f,.626f,.562f)*scratch*(.38f+strength*.46f);
   }
   float rib=(.379f+.623f*grain)*sat(-dot(ray,n));
   float marking=smooth(.116f,.493f,w)*smooth(.693f,.317f,w)*smooth(.367f,.676f,mottled);
   float ridge=.5f+.5f*sinf(grooves(w,b));
   rgb*=V(.731f,.836f,.897f)*(.676f+.23f*under+.193f*pleat*ridge+.226f*flakes);
   rgb+=V(.081f,.201f,.211f)*smooth(.72f,1.661f,strength)*rib*side*(.323f+.386f*marking);
   float curve=min(b,tau-b)-angleMouth(w);
   float jaw=gauss((curve-.124f)*24.3f)*smooth(.26f,.14f,w);
   rgb+=V(.156f,.221f,.208f)*jaw*sat(.32f+1.81f*mottled);
   rgb*=1-.49f*gauss(curve*22.f)*smooth(.26f,.178f,w);
  }
  if(h.type==FIN){
   float m=fb(17.f*h.v+9.32f*h.u,23.14f*h.v+23.31f*h.u);
   float line=smooth(.742f,.991f,abs(cosf(h.u*tau)));
   rgb*=.697f+.629f*m;
   {
    float spots=smooth(.07f,.463f,h.v)*smooth(.849f,.47f,h.v);
    rgb*=.817f+.362f*fb(h.v*68.91f,24.71f*h.u+.641f*m);
    rgb+=V(.371f,.583f,.524f)*spots*smooth(.615f,.84f,m)*(.728f+.771f*strength);
   }
   rgb+=V(.539f,.651f,.671f)*line*(.107f+.321f*strength)*smooth(.131f,.379f,h.v);
  }
  if(h.type==TAIL)rgb*=V(.713f,.863f,.884f);
  if(h.type==PUPIL)rgb*=.32f;
  if(h.type==HIDE||h.type==FIN||h.type==PEARL||h.type==TAIL){
   // Light through travelling folds in the surface. Evaluated in world
   // space, modulated by the refracted irradiance and the local normal.
   float xw=p.x+.169f*p.y,zw=p.z-.177f*p.y;
   float current=flux.surface(xw,zw);
   float bend=fb(.621f*xw+current*.26f-sec*.073f,1.27f*zw+.481f*current+sec*.093f);
   float lane=fb(1.326f*xw+1.731f*bend+.364f*current-.237f*sec,
                 1.85f*zw+1.031f*bend-.417f*current+.231f*sec);
   float focus=gauss((lane-.514f)*23.28f);
   float second=gauss((lane+.537f*grain-.619f)*34.91f);
   float level=flux.get(p);
   float fleck=(.693f*focus+.453f*second)*(.12f+smooth(.61f,1.51f,level));
   float sweep=powf(sat(dot(n,norm(V(.021f,.94f,-.653f)))),2.88f);
   float crown=smooth(.16f,.82f,n.y-.312f*n.z);
   float sheen=(.341f+.842f*sweep+.31f*fres)*(.19f+.671f*oc);
   if(h.type==HIDE){
    float b=tau*h.u,w=h.v;
    float keel=smooth(.21f,-.35f,cosf(b));
    float throat=smooth(.72f,.431f,w)*keel;
    float high=smooth(.294f,.91f,cosf(b));
    float loin=smooth(.081f,.47f,w)*smooth(.87f,.52f,w);
    float velour=(.62f+.211f*sinf(grooves(w,b)-.611f));
    rgb*=V(.681f,.775f,.791f)*(.794f-.173f*loin+.392f*high+throat*(.159f+.331f*velour));
    float jaw=min(b,tau-b)-angleMouth(w);
    rgb*=1-.43f*gauss(23*jaw)*smooth(.264f,.117f,w);
    rgb+=V(.421f,.633f,.564f)*gauss((jaw-.082f)*28.7f)*smooth(.237f,.052f,w)*(.361f+.773f*strength);
    float ridge=gauss((jaw+.061f)*15.64f)*smooth(.263f,.14f,w);
    rgb+=V(.079f,.296f,.331f)*ridge*(.14f+.833f*level);
    rgb+=V(.43f,.963f,.827f)*fleck*(.089f+1.41f*crown)*sheen;
    rgb+=V(.167f,.573f,.692f)*(.23f+1.19f*fleck)*sweep*(.53f+.54f*level)*oc;
    float edge=powf(sat(1+dot(n,ray)),3.27f);
    rgb+=V(.151f,.651f,.717f)*edge*crown*(.13f+.67f*strength);
    float gill=gauss((w-.34f)*15.f)*gauss((min(b,tau-b)-1.731f)*3.457f);
    rgb*=1-.53f*gill;
   }
   if(h.type==FIN){
    float lit=smooth(.324f,.976f,cosf(h.u*tau));
    float hand=smooth(.021f,.467f,h.v);
    rgb*=.526f+.41f*hand+.193f*lit;
    rgb+=V(.719f,.991f,.871f)*lit*hand*(.11f+.56f*strength);
    rgb+=V(.633f,1.034f,1.039f)*fleck*(.51f+.39f*hand)*(.347f+.65f*strength);
   }
   if(h.type==FIN){
    // Preserve the little high-frequency sun paths on the pale edge,
    // holding the larger bright patches below the highlight shoulder.
    float rind=smooth(.378f,.927f,fb(32.6f*h.v+3.4f*h.u,11.07f*h.u+.383f*flakes));
    float peak=max(rgb.x,max(rgb.y,rgb.z));
    float brake=1.f/(1.f+.273f*max(0.f,peak-.197f));
    rgb=rgb*V(.784f,.747f,.813f)*(.841f+.182f*rind+.167f*flakes)*brake
       +V(.116f,.213f,.242f)*fleck*(.36f+.79f*rind);
   }
   if(h.type==PEARL)rgb+=albedo*V(.83f,1.18f,1.21f)*(.193f+.67f*strength);
   if(h.type==TAIL)rgb+=V(.119f,.41f,.468f)*(.046f+.921f*fleck)*(.231f+.81f*sheen);
  }

 }
 return rgb;
}
