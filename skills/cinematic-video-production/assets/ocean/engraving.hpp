#pragma once
// One set of markings in body coordinates, including the four healed scratches
// and small, eroded spots. Nothing swims over the skin.
V patina(V base,float s,float a,float texture){
 if(s>.919f||s<.018f)return base;
 float y=cosf(a);
 if(y>.65f)return base;
 float patch=0,scratch=0;
 const float p[][4]={{.046f,-.27f,.019f,.12f},{.117f,-.48f,.032f,.19f},
 {.245f,-.55f,.064f,.21f},{.337f,-.33f,.041f,.16f},{.381f,-.19f,.023f,.11f},
 {.416f,-.39f,.028f,.081f},{.614f,-.64f,.073f,.13f},{.837f,-.21f,.023f,.082f}};
 float r=fb(48*s+17.91f,a*4.81f);
 float e=.37f*(r-.5f)+.53f*(texture-.51f);
 for(auto &q:p){
  float d=sq((s-q[0])/q[2])+sq((y-q[1])/q[3]);
  patch=max(patch,smooth(1.26f,.66f,d+e*1.48f));
 }
 const float scars[][5]={{.288f,.16f,.348f,-.08f,.012f},{.307f,.22f,.367f,-.04f,.007f},
 {.326f,.26f,.375f,.06f,.004f},{.587f,.38f,.633f,.24f,.006f}};
 for(auto& q:scars){
  float x=15.6f*(s-q[0]),v=1.26f*(y-q[1]),dx=15.6f*(q[2]-q[0]),dy=1.26f*(q[3]-q[1]);
  float t=sat((x*dx+v*dy)/(dx*dx+dy*dy));
  float d=sq(x-t*dx)+sq(v-t*dy+.014f*sinf(t*3.36f)+e*.026f);
  float variance=sq(.017f+q[4]*1.88f)*(1.31f-.56f*t);
  scratch=max(scratch,expf(-d/variance));
 }
 float amount=.729f*scratch+patch*(.168f+.457f*sq(texture));
 return lerp2(base,color(0xbdd4bb)*(.71f+.49f*texture),sat(amount));
}
void encrust(float t){
 Rng r(17031);
 const float groups[][4]={{.062f,.07f,17,.17f},{.129f,-.19f,11,.13f},
 {.273f,-.46f,24,.22f},{.895f,.05f,9,.09f}};
 for(auto& q:groups)for(int i=0;i<q[2];i++){
  float s=q[0]+r(-q[3],q[3])/15.61f;
  float a=-acosf(q[1])+r(-q[3],q[3]);
  V pos=body(s,a,t);
  V n=norm(pos-spine(s,t)),axis=norm(cross(n,X)),b=cross(n,axis);
  float R=r(.008f,.034f);int K=7+r.s%5;
  V tone=lerp2(color(0x557a74),color(0xccc793),r());
  whale.patch(K,3,PEARL,tone,[&](float u,float v){
   float radius=v<.2f?1.23f:v<.5f?.736f:v<.8f?.408f:.238f;
   float h=v<.2f?-.31f:v<.5f?.822f:v<.8f?.923f:.1f;
   V V1=axis*cosf(tau*u)+b*sinf(tau*u);
   return pos+(n*h+V1*radius)*R;
  },true);
 }
}
