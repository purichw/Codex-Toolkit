// A fixed aerial view. Coordinates in metres, Y forward, Z up.
// Compile as C++17. The depth buffer resolves trees, roofs, rock and water.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <vector>
#include <stdexcept>
#include <string>
using namespace std;
struct V {
    double x=0, y=0, z=0;
    V operator+(V b) const {return {x+b.x,y+b.y,z+b.z};}
    V operator-(V b) const {return {x-b.x,y-b.y,z-b.z};}
    V operator*(double a) const {return {x*a,y*a,z*a};}
    V operator*(V b) const {return {x*b.x,y*b.y,z*b.z};}
    double dot(V b) const {return x*b.x+y*b.y+z*b.z;}
    V cross(V b) const {return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
    V unit() const {return *this*(1./sqrt(max(1.e-16,dot(*this))));}
};
double sat(double x){return clamp(x,0.,1.);}
double sm(double a,double b,double x){double v=sat((x-a)/(b-a));return v*v*(3.-2.*v);}
double bell(double x){return exp(-x*x);}
template<class T> T mix(T a,T b,double x){return a+(b-a)*x;}
uint32_t hash32(uint32_t k){
    k^=k>>16;k*=0x7feb352d;k^=k>>15;k*=0x846ca68b;k^=k>>16;return k;
}
double h(int i,int j){return hash32(uint32_t(i)*0x9e3779b9u+uint32_t(j)*0x4f1bbcddu)/4294967296.;}
uint32_t seed=4481;
double rnd(){return hash32(++seed)/4294967296.;}
double range(double a,double b){return mix(a,b,rnd());}
double noise(double x,double y){
    int i=floor(x),j=floor(y); x-=i;y-=j;
    x*=x*(3.-2.*x);y*=y*(3.-2.*y);
    return mix(mix(h(i,j),h(i+1,j),x),mix(h(i,j+1),h(i+1,j+1),x),y)*2-1;
}
double field(double x,double y,int n=5,bool crag=false){
    double f=0,a=.56;
    for(int j=0;j<n;++j){
        double k=noise(x,y);
        f+=a*(crag?.65-1.9*abs(k):k);
        double q=x*1.642-y*1.23+21.;
        y=x*1.23+y*1.642-19.;
        x=q; a*=.525;
    }
    return f;
}
constexpr double pitch=.17462896, H=310.;
const double S=sin(pitch),C=cos(pitch);
int scale=2,w=768*scale,ht=432*scale;
const V sun=V{.273,1,.046}.unit();
V project(V p){
    const double d=p.y*C-(p.z-H)*S;
    return {(384+768*p.x/d)*scale,(216-768*(p.y*S+(p.z-H)*C)/d)*scale,d};
}
V ray(double x,double y){
    double v=(216-y)/768.;
    return V{(x-384)/768.,C+S*v,-S+C*v}.unit();
}
struct P {unsigned char r,g,b;};
vector<P> frame;
vector<float> zmap;
vector<unsigned char> role;
unsigned char channel8(double x){return (unsigned char)clamp(x+.5,0.,255.);}
P rgb(V c){return {channel8(c.x),channel8(c.y),channel8(c.z)};}
V sky(double x,double y){
    V r=ray(x,y);
    double d=(r-sun).dot(r-sun);
    V base=mix(V{243,147,88},V{77,90,155},sm(-.017,.15,r.z));
    double f=field(r.x*3+32.,r.z*25+17.,5);
    base=mix(base,V{255,210,164},sm(.04,.63,f)*.55);
    base=mix(base,V{244,135,87},sm(.03,.83,-f)*.29);
    return base+V{35,24,14}*exp(-d*18)+V{38,44,28}*exp(-d*140)
         +V{52,50,35}*exp(-d*1050)+V{160,151,146}*sm(.000188,.00015,d);
}
void pixel(int x,int y,double z,V col,int mat=0){
    if(unsigned(x)>=unsigned(w)||unsigned(y)>=unsigned(ht))return;
    int i=x+y*w;
    if(z>=zmap[i]||z<=0)return;
    frame[i]=rgb(col);zmap[i]=float(z);role[i]=mat;
}
void tri(V a,V b,V c,V col,int mat=0){
    int x0=max(0,(int)ceil(min({a.x,b.x,c.x})-.5)),x1=min(w-1,(int)floor(max({a.x,b.x,c.x})-.5));
    int y0=max(0,(int)ceil(min({a.y,b.y,c.y})-.5)),y1=min(ht-1,(int)floor(max({a.y,b.y,c.y})-.5));
    if(x0>x1||y0>y1)return;
    V r=b-a,s=c-a;
    double det=r.x*s.y-r.y*s.x;
    if(abs(det)<1.e-8)return;
    for(int y=y0;y<=y1;++y){
        double x=x0+.5-a.x,z=y+.5-a.y;
        double u=(x*s.y-z*s.x)/det, v=(z*r.x-x*r.y)/det;
        for(int j=x0;j<=x1;++j,u+=s.y/det,v-=r.y/det){
            if(min({u,v,1.-u-v})>=-1.e-6)pixel(j,y,a.z+u*r.z+v*s.z,col,mat);
        }
    }
}
void face(V a,V b,V c,V d,V col,int mat=0){
    a=project(a);b=project(b);c=project(c);d=project(d);
    tri(a,b,c,col,mat);tri(a,c,d,col,mat);
}
double channel(double y){
    return .165*y+(65.*sin((y-716.)/80.)+45.*sin((y-682.)/180.))*sm(2400.,1170.,y)
         +117*sin((y-1650)/220)*sm(1000.,1460.,y)+182.*sm(1600.,2300.,y);
}
double bank(double x,double y){
    double g=.05*(channel(y+10)-channel(y-10));
    return abs(x-channel(y))/sqrt(1.+g*g)-19.-8.*noise(y/87,134)-3.*noise(y/25,3)-1.7*noise(y/7,7);
}
double lane(double y){return 333.+20.*sin(y/67)+26.*sin((y-741)/48)+.065*(y-840);}
double ground(double x,double y){
    double d=bank(x,y);
    double flat=max(0.,d);
    double hill=field(x/148,y/197,4),detail=field(x/44+37,y/49+10,4);
    double low=flat*(.09+.09*hill)+4*detail+sm(76.,236.,flat)*(31+39*hill+14*detail);
    if(x>0&&y<1300.)low=mix(low,25.+.105*(x-355)+.04*(y-800)+3*hill+.6*detail,
                           sm(1160.,989.,y)*sm(560.,411.,x)*sm(259.,328.,x)*sm(1.,36.,d));
    low=mix(-2.+.27*d+.38*detail,low,sm(-9.,28.,d));
    double far=field(x*.0047+8,y*.0041-4,5,true);
    double ridge=sm(1150.,2460.,y)*(86+hill*97+far*125)*sm(6.,220.,flat);
    double land=low+ridge;
    double q=x/y;
    if(y>2100.){
        double sp=field(x/470.,y/389.,7,true);
        double cap=bell((y-(5080.+630*sin(q*13.)))/900.);
        double middle=bell((y-(3450.+230*sin(q*18.)))/365.);
        double cove=bell((q-.254)/.086);
        double shape=.83+.31*sin(18*q-.87)+.13*sin(54*q+2.);
        double mass=cap*(318.+179.*shape+225*sp+37*far)+middle*(159+143*sp+28*far+23*shape);
        double mountain=148.+(1.-.64*cove)*mass+88*hill+37*far;
        land=mix(land,mountain,sm(2150.,2990.,y));
    }
    return land;
}
V haze(V color,V p){
    double y=p.y,height=p.z;
    double a=(1.-exp(-max(0.,y-280.)*.000364));
    double bloom=bell((p.x/y-.274)/.128);
    double mist=sm(165.,12.,height)*sm(640.,1320.,y)*(.48+.35*noise(p.x/247.,p.y/81.));
    V air=mix(V{84,118,148},V{245,162,123},sm(830.,4740.,y));
    air=air+V{37,28,9}*bloom;
    a=sat(a+.34*mist+.04*sm(920.,1670.,y));
    return mix(color,air,a)+V{46,28,14}*(.16+.95*bloom)*sm(320.,1800.,y)+V{105,78,68}*mist;
}
double path_dist(double x,double y){
    return min(abs(x-lane(y)),abs(x-304.-.045*(y-780)-8.*sin(y/69)));
}
V earth(V p,V n){
    double a=field(p.x/65,p.y/81,3), b=noise(p.x/8,p.y/7);
    double lit=max(0.,n.dot(sun)), f=.63+.32*n.z+.09*b+.32*a;
    double rock=sm(.90,.51,n.z)+sm(180.,430.,p.z);
    V col=mix(V{27,44,49},V{115,103,59},sat(.45+1.35*a))*f;
    col=mix(col,V{73,71,79}*(.68+.41*n.z+.28*a+.13*b),sat(rock));
    if(p.z>355){
        double snow=sm(454.,540.,p.z-73.*(1.-n.z)+67*a)*sm(.22,.79,n.z+b*.23);
        col=mix(col,V{174,167,177}*(.8+.2*n.z+.14*a),snow);
    }
    col=col+V{152,105,49}*(lit*(.9+.45*a));
    if(p.y<1650&&p.x>0&&p.z>4){
        double u=path_dist(p.x,p.y);
        col=mix(col,V{162,118,83}*(.76+lit+.12*b),sm(3.25,1.,u));
    }
    if(p.z<3.)col=mix(col,V{122,120,104}*(.66+.45*b+.6*lit),sm(3.,-.5,p.z));
    return haze(col,p);
}
void hills(){
    vector<V> last,now;
    const int N=1060*scale;
    last.resize(N+1);now.resize(N+1);
    for(double y=363.;y<7140.;y*=1.+.0022/scale){
        for(int ix=0;ix<=N;ix++){
            double x=(ix/(double)N-.5)*y*1.24;
            now[ix]={x,y,ground(x,y)};
        }
        if(y>363.01)for(int i=0;i<N;i++){
            V a=last[i],b=last[i+1],c=now[i+1],d=now[i];
            V A=project(a),B=project(b),D=project(d),E=project(c);
            if(min({A.x,B.x,D.x,E.x})>w||max({A.x,B.x,D.x,E.x})<0)continue;
            if(min({A.y,B.y,D.y,E.y})>ht||max({A.y,B.y,D.y,E.y})<0)continue;
            V core=(a+b+c+d)*.25;
            tri(A,B,D,earth(core,(b-a).cross(d-a).unit()));
            tri(D,B,E,earth(core,(b-d).cross(c-d).unit()));
        }
        now.swap(last);
    }
    // The water shares the actual valley floor and intersects its banks at Z=0.
    for(int j=0;j<ht;j++)for(int i=0;i<w;i++){
        V r=ray((i+.5)/scale,(j+.5)/scale);
        if(r.z>-.005)continue;
        V p=r*(-H/r.z);
        p.z=0;
        auto pos=project(p);
        if(pos.z>=zmap[i+j*w]||p.y>2300||p.y<400)continue;
        double shore=bank(p.x,p.y);
        double rip=field(p.x/7,p.y/11,3);
        double glow=bell((r.x-.222+.027*rip)/.082);
        double flash=sm(.23,.65,field(p.x/3,p.y/2,3)+.4*glow);
        V col=mix(V{49,99,101},V{197,144,86},.25+.55*glow+.13*rip);
        col=col+V{118,121,87}*(flash*glow+.19*noise(p.x/5,p.y/4));
        col=col*(.71+.29*sm(4.,-11.,shore));
        pixel(i,j,pos.z,haze(col,p),1);
    }
}
struct Home {double x,y,z,angle,wide,deep,high;bool tower;};
vector<Home> village;
vector<V> chimneys;
void settle(){
    for(int i=0;i<134;i++){
        bool high=i>88;
        double y=i==0?879.:range(672.,high?1650.:1160.);
        double x=i==0?329.:high?channel(y)-range(48,137):lane(y)+range(-64,57);
        if(bank(x,y)<30.||path_dist(x,y)<7.||y<=650.)continue;
        bool collision=false;
        for(const auto& f:village)if(hypot(x-f.x,y-f.y)<24.)collision=true;
        if(collision)continue;
        double angle=range(-.62,.58);
        double wx=range(3.9,7.6),dy=range(3.3,6.),htop=range(5.,10.);
        double lo=1.e9,hi=-lo;
        for(int j=-2;j<=2;j++)for(int k=-2;k<=2;k++){
            double z=ground(x+j*wx*.5*cos(angle)-k*dy*.5*sin(angle),
                            y+j*wx*.5*sin(angle)+k*dy*.5*cos(angle));
            lo=min(lo,z);hi=max(hi,z);
        }
        if(hi-lo>6.)continue;
        bool tower=village.empty();
        village.push_back({x,y,hi+.25,angle,wx,dy,tower?15.:htop,tower});
    }
}
void houses(){
    for(const auto& house:village){
        double x=house.x,y=house.y,z=house.z,g=house.angle;
        double wid=house.wide,dep=house.deep,high=house.high;
        bool tall=house.tower;
        const double dx=cos(g),dy=sin(g);
        auto pt=[&](double u,double v,double a)->V{return {x+dx*u-dy*v,y+dy*u+dx*v,z+a};};
        auto surface=[&](V a,V b,V c,V d,V tone,int m=0){
            face(a,b,c,d,haze(tone,{x,y,z}),m);
        };
        V wall=mix(V{116,87,70}, V{201,166,118},rnd());
        V roof=mix(V{36,53,74},V{144,60,39},rnd());
        double k=high+range(2.1,4.4);
        int cue=2+(int)(rnd()*56);
        for(int i:{-1,1}){
            double u=wid*i,v=dep*i;
            surface(pt(-wid,v,-8),pt(wid,v,-8),pt(wid,v,high),pt(-wid,v,high),wall*.68);
            surface(pt(u,-dep,-8),pt(u,dep,-8),pt(u,dep,high),pt(u,-dep,high),wall*(i>0?.87:.53));
            surface(pt(u,-dep,high),pt(u,dep,high),pt(u,0,k),pt(u,0,k),wall*.86);
            surface(pt(-wid-.7,v*1.16,high-.41),pt(wid+.7,v*1.16,high-.41),
                    pt(wid+.7,0,k),pt(-wid-.7,0,k),roof*(i<0?.67:1.24));
            surface(pt(u,-dep,high),pt(u*.98,-dep,high),pt(u*.98,dep,high),pt(u,dep,high),wall*.86);
            surface(pt(-wid, v,-5),pt(wid,v,-5),pt(wid,v,.15),pt(-wid,v,.15),V{47,50,58});
        }
        for(double u=-wid+1.33;u<wid-.5;u+=2.96){
            for(double a=1.8;a<high-1.3;a+=3.45){
                surface(pt(u-.61,-dep-.09,a-.73),pt(u+.61,-dep-.09,a-.73),
                        pt(u+.61,-dep-.09,a+.73),pt(u-.61,-dep-.09,a+.73),V{25,32,36},rnd()<.66?cue:0);
            }
        }
        if(tall){
            for(int i:{-1,1}){
                V top=pt(0,0,k+13.);
                surface(pt(-wid,dep*i,high-.5),pt(wid,dep*i,high-.5),top,top,V{49,57,72});
                surface(pt(wid*i,-dep,high-.5),pt(wid*i,dep,high-.5),top,top,V{103,85,65});
            }
        }else if(rnd()<.53){
            double u=wid*.57;
            surface(pt(u-.51,-.83,k-1.5),pt(u+.51,-.83,k-1.5),pt(u+.51,-.83,k+1.86),pt(u-.51,-.83,k+1.86),V{66,42,32});
            if(y<1000&&rnd()<.55)chimneys.push_back(project(pt(u,-.83,k+1.85)));
        }
    }
}
void grove(){
    for(int i=0;i<252000;i++){
        double y=range(420.,3200.),x=range(-.54,.54)*y;
        if(x<-.52*y)continue;
        double d=bank(x,y);
        if(d<8.|| (x>0&&y<1650&&path_dist(x,y)<5.5))continue;
        double density=field(x/71,y/71,4);
        if(density<-.41|| (d<55&&density<.03))continue;
        if(y<1750.){
            bool close=false;
            for(auto house:village)if(abs(x-house.x)<house.wide+3&&abs(y-house.y)<house.deep+4){
                close=true;break;
            }
            if(close|| (x>260&&x<423&&y<1120&&density<.22&&rnd()<.78))continue;
        }
        double z=ground(x,y);
        if(z<.1||z>380.)continue;
        double size=range(4,18)*(1.+density*.54)*mix(.58,1.,sm(22.,71.,d));
        V root=project({x,y,z-2});
        if(root.x<-6||root.x>w+6||root.y<0||root.y>ht+60)continue;
        V top=project({x,y,z+size});
        double height=root.y-top.y;
        if(height<.2)continue;
        double radius=height*range(.093,.182);
        double gain=range(.84,1.22);
        double key=sat(noise(x/182.,y/156.)+.25);
        V tone=mix(V{12,33,39},V{38,59,45},rnd())*gain;
        V low=haze(tone,{x,y,z});
        V high=haze(tone+V{72,49,21}*(key+.18),{x,y,z+size});
        for(int j=(int)floor(top.y);j<=int(root.y);j++){
            double v=sat((j+.5-top.y)/height);
            double r=max(.48,radius*min(1.,v*1.38)*range(.62,1.06));
            double u=mix(top.x,root.x,v);
            for(int ii=int(u-r);ii<=int(u+r);ii++){
                double f=(ii+.5-u)/r;
                if(abs(f)>1.12)continue;
                double l=sat(.86-v+.23*f+.25*h(ii,j));
                pixel(ii,j,mix(top.z,root.z,v),mix(low,high,l));
            }
        }
    }
}
int main(int argc,char** argv){
    if(argc!=3)return 2;
    scale=atoi(argv[1]);
    if(scale<1||scale>4)return 2;
    w=768*scale;ht=432*scale;
    string where=argv[2];
    for(auto suffix:{".ppm",".z",".id",".txt"})if(ifstream(where+suffix).good())return 3;
    frame.resize(w*ht);zmap.assign(w*ht,1.e5);role.assign(w*ht,0);
    for(int j=0;j<ht;j++)for(int i=0;i<w;i++)frame[i+j*w]=rgb(sky((i+.5)/scale,(j+.5)/scale));
    hills();settle();houses();grove();
    ofstream out(where+".ppm",ios::binary),depth(where+".z",ios::binary),ids(where+".id",ios::binary);
    ofstream list(where+".txt");
    out<<"P6\n"<<w<<" "<<ht<<"\n255\n";
    out.write((char*)frame.data(),frame.size()*sizeof(P));
    depth.write((char*)zmap.data(),zmap.size()*sizeof(float));
    ids.write((char*)role.data(),role.size());
    for(auto v:chimneys)list<<v.x/scale<<" "<<v.y/scale<<" "<<v.z<<"\n";
    printf("%d x %d, %zu buildings, %zu smoke emitters\n",w,ht,village.size(),chimneys.size());
    out.close(); depth.close(); ids.close(); list.close();
    return out&&depth&&ids&&list?0:1;
}
