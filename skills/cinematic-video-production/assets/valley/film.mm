#import <Metal/Metal.h>
#import <Foundation/Foundation.h>
#include <chrono>
#include <cstdio>
#include <cstring>
#include <algorithm>
#include <vector>
#include <string>
#include <fstream>
using namespace std;
id<MTLDevice> dev;
id<MTLLibrary> lib;
id<MTLCommandQueue> queueGPU;
id<MTLDepthStencilState> depthTest;
struct Uniforms{float w,h,frame,world,camera,dx,dy,weight,iter,lx,ly,level,inspect,locked;};
id<MTLTexture> tex(int w,int h,MTLPixelFormat fmt) {
    auto d=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:fmt width:w height:h mipmapped:NO];
    d.usage=MTLTextureUsageShaderRead|MTLTextureUsageRenderTarget|(fmt==MTLPixelFormatDepth32Float?0:MTLTextureUsageShaderWrite);
    d.storageMode=MTLStorageModePrivate;
    return [dev newTextureWithDescriptor:d];
}
void fail(NSString *why){fprintf(stderr,"%s\n",why.UTF8String);exit(2);}
id<MTLRenderPipelineState> rps(NSString *vs,NSString *fs) {
    auto p=[MTLRenderPipelineDescriptor new];
    p.vertexFunction=[lib newFunctionWithName:vs];
    if(fs){p.fragmentFunction=[lib newFunctionWithName:fs];p.colorAttachments[0].pixelFormat=MTLPixelFormatRGBA16Float;}
    p.depthAttachmentPixelFormat=MTLPixelFormatDepth32Float;
    NSError* err=nil;auto v=[dev newRenderPipelineStateWithDescriptor:p error:&err];if(!v)fail(err.description);
    return v;
}
id<MTLComputePipelineState> cps(NSString *f){
    NSError* err=nil;
    auto a=[lib newFunctionWithName:f];if(!a)fail(f);
    auto v=[dev newComputePipelineStateWithFunction:a error:&err];if(!v)fail(err.description);
    return v;
}
float seq(int n,int base) {float v=0,f=1;for(++n;n;n/=base){f/=base;v+=f*(n%base);}return v;}
double tick(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int argc,char** argv){@autoreleasepool{
    if(argc<6){fprintf(stderr,"film DEST WIDTH SPP STEP frames(comma or start:end) [camera] [world] [inspect 0..2]\n");return 1;}
    string dest=argv[1];if(dest.find_first_not_of("abcdefghijklmnopqrstuvwxyz0123456789_-")!=string::npos||dest.empty())return 2;
    bool stream=dest=="pipe";
    int w=atoi(argv[2]),h=w*5/12,s=atoi(argv[3]),step=atoi(argv[4]);if(w<96||w>4096||s<1||s>64||step<1)return 2;
    vector<int> frames;
    int a,b;
    if(sscanf(argv[5],"%d:%d",&a,&b)==2){for(int i=a;i<b;i+=step)frames.push_back(i);}
    else{for(char*tok=strtok(argv[5],",");tok;tok=strtok(nullptr,","))frames.push_back(atoi(tok));}
    int ca=argc>6?atoi(argv[6]):-1, wo=argc>7?atoi(argv[7]):-1;
    int mode=argc>8?atoi(argv[8]):0;
    if(mode<0||mode>2||frames.empty())fail(@"invalid film gate");
    dev=MTLCreateSystemDefaultDevice();if(!dev)fail(@"No GPU");
    queueGPU=[dev newCommandQueue];NSError *err=nil;
    NSMutableString* code=[NSMutableString new];
    for(NSString* file in @[@"scene.metal",@"surfaces.metal",@"optic.metal"]){
        NSString* m=[NSString stringWithContentsOfFile:file encoding:NSUTF8StringEncoding error:&err];if(!m)fail(err.description);
        [code appendString:m];[code appendString:@"\n"];
    }
    lib=[dev newLibraryWithSource:code options:nil error:&err];if(!lib)fail(err.description);
    auto shad=rps(@"shadeVertex",nil), solid=rps(@"moveVertex",@"surface"), env=rps(@"horizonVertex",@"sky");
    auto lens=cps(@"lens"), down=cps(@"downsample"), film=cps(@"resolve");
    auto desc=[MTLDepthStencilDescriptor new];desc.depthCompareFunction=MTLCompareFunctionGreater;desc.depthWriteEnabled=YES;
    depthTest=[dev newDepthStencilStateWithDescriptor:desc];
    auto color=tex(w,h,MTLPixelFormatRGBA16Float),depth=tex(w,h,MTLPixelFormatDepth32Float);
    int ss=w>=1500?4096:2048;
    auto shadow=tex(ss,ss,MTLPixelFormatDepth32Float);
    id<MTLTexture> pyramid[8];for(int i=0;i<8;i++)pyramid[i]=tex(max(1,w>>i),max(1,h>>i),MTLPixelFormatRGBA16Float);
    id<MTLBuffer> out=[dev newBufferWithLength:w*h*4 options:MTLResourceStorageModeShared];
    ifstream geo("world.bin",ios::binary);
    uint32_t nv=0,ni=0,si=0; geo.read((char*)&nv,4);geo.read((char*)&ni,4);geo.read((char*)&si,4);
    if(!nv||nv>8000000||!ni||ni>40000000||si>ni)fail(@"geometry file invalid");
    auto vertices=[dev newBufferWithLength:48*nv options:MTLResourceStorageModeShared],indices=[dev newBufferWithLength:4*ni options:MTLResourceStorageModeShared];
    geo.read((char*)vertices.contents,48*nv);geo.read((char*)indices.contents,4*ni);
    if(!geo)fail(@"mesh truncated");
    fprintf(stderr,"%s, %u vertices, %u triangles, %dx%d @ %d samples\n",dev.name.UTF8String,nv,ni/3,w,h,s);
    double st=tick();int num=0;
    for(int fi:frames){@autoreleasepool{
        double t0=tick(); char path[256];snprintf(path,sizeof(path),"%s/%04d.bgra",dest.c_str(),fi);
        if(!stream && ifstream(path).good())fail(@"choose a fresh frame destination");
        for(int k=0;k<s;k++){@autoreleasepool{
            float t=fi+((k+.5f)/s-.5f)*.48f;
            float rad=sqrtf((k+.5f)/s),az=k*2.399963f;
            Uniforms u={(float)w,(float)h,(float)fi,wo<0?t:(float)wo,ca<0?t:(float)ca,s==1?0:seq(k,2)-.5f,s==1?0:seq(k,3)-.5f,1.f/(k+1),(float)k,s==1?0:cosf(az)*rad,s==1?0:sinf(az)*rad,0,(float)mode,wo<0?0.f:1.f};
            id<MTLCommandBuffer> cb=[queueGPU commandBuffer];
            for(int pass=0;pass<2;pass++){
                if(pass==0 && k>0)continue;
                auto target=[MTLRenderPassDescriptor renderPassDescriptor];
                target.depthAttachment.texture=pass?depth:shadow;
                target.depthAttachment.loadAction=MTLLoadActionClear;
                target.depthAttachment.storeAction=MTLStoreActionStore;
                target.depthAttachment.clearDepth=0;
                if(pass){
                    auto att=target.colorAttachments[0];att.texture=color;att.loadAction=MTLLoadActionClear;att.storeAction=MTLStoreActionStore;
                }
                auto enc=[cb renderCommandEncoderWithDescriptor:target];
                [enc setDepthStencilState:depthTest];
                [enc setVertexBuffer:vertices offset:0 atIndex:0];
                [enc setVertexBytes:&u length:sizeof(u) atIndex:1];
                if(pass){
                    [enc setFragmentBytes:&u length:sizeof(u) atIndex:1];[enc setFragmentTexture:shadow atIndex:0];
                }
                [enc setRenderPipelineState:pass?solid:shad];
                [enc drawIndexedPrimitives:MTLPrimitiveTypeTriangle indexCount:pass?ni:si indexType:MTLIndexTypeUInt32 indexBuffer:indices indexBufferOffset:0];
                if(pass){[enc setRenderPipelineState:env];[enc drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];}
                [enc endEncoding];
            }
            for(int j=0;j<(k+1==s?9:1);j++){
                u.level=j;
                auto enc=[cb computeCommandEncoder];[enc setComputePipelineState:j==0?lens:j==8?film:down];
                [enc setBytes:&u length:sizeof(u) atIndex:0];
                if(j==0){[enc setTexture:color atIndex:0];[enc setTexture:depth atIndex:1];[enc setTexture:pyramid[0] atIndex:2];}
                else if(j==8){for(int l=0;l<8;l++)[enc setTexture:pyramid[l] atIndex:l];[enc setBuffer:out offset:0 atIndex:1];}
                else{[enc setTexture:pyramid[j-1] atIndex:0];[enc setTexture:pyramid[j] atIndex:1];}
                auto dst=pyramid[j==8?0:j];
                [enc dispatchThreads:MTLSizeMake(dst.width,dst.height,1) threadsPerThreadgroup:MTLSizeMake(16,8,1)];
                [enc endEncoding];
            }
            [cb commit];[cb waitUntilCompleted];if(cb.error)fail(cb.error.description);
        }}
        FILE *f=stream?stdout:fopen(path,"wbx");
        if(!f)fail(@"need a new output file");
        if(fwrite(out.contents,4,w*h,f)!=w*h)fail(@"write failed");
        if(stream){if(fflush(f))fail(@"pipe closed");}else if(fclose(f))fail(@"file close failed");
        if(++num%10==0||num<4||fi==frames.back())fprintf(stderr,"%04d last %.3fs avg %.3fs total %.2fs\n",fi,tick()-t0,(tick()-st)/num,tick()-st);
    }}
}}
