// Real-time, muted AVPlayer media output. No Apple display or window is driven.
// macOS, local CFR 30fps SDR MP4 only. Compile in a new work folder, see revision.md.
#import <Foundation/Foundation.h>
#import <AVFoundation/AVFoundation.h>
#import <CoreMedia/CoreMedia.h>
#import <CoreVideo/CoreVideo.h>
static AVPlayer *player;
static AVPlayerItem *item;
static AVPlayerItemVideoOutput *output;
static id observer,endwatch,stallwatch,failwatch;
static int64_t last=-1,n=0,w=0,h=0,misses=0,repeats=0,empty=0,stalls=0,callbacks=0;
static double started=0,first=-1,prev=-1,biggest=0,requested=1;
static NSString *name,*out;
static NSMutableArray *pts,*seen;
static double now(void){return CMTimeGetSeconds(CMClockGetTime(CMClockGetHostTimeClock()));}
static void fail(NSString *reason){fprintf(stderr,"video clock: %s\n",reason.UTF8String);exit(11);}
static void tick(CMTime position){
    @autoreleasepool {
        callbacks++;
        if(!CMTIME_IS_NUMERIC(position)||![output hasNewPixelBufferForItemTime:position])return;
        CMTime display=kCMTimeInvalid;
        CVPixelBufferRef pixels=[output copyPixelBufferForItemTime:position itemTimeForDisplay:&display];
        if(!pixels){empty++;return;}
        double stamp=now();
        if(!CMTIME_IS_NUMERIC(display))fail(@"untimed frame");
        int64_t current=llround(30.*CMTimeGetSeconds(display));
        w=CVPixelBufferGetWidth(pixels);
        h=CVPixelBufferGetHeight(pixels);
        if(w<64||h<36||!CVPixelBufferIsPlanar(pixels))fail(@"unexpected buffer format");
        if(current!=last){
            if(first<0)first=stamp;
            if(prev>0)biggest=fmax(biggest,stamp-prev);
            if(current!=last+1)misses++;
            CVPixelBufferLockBaseAddress(pixels,kCVPixelBufferLock_ReadOnly);
            const uint8_t *base=CVPixelBufferGetBaseAddressOfPlane(pixels,0);
            size_t stride=CVPixelBufferGetBytesPerRowOfPlane(pixels,0);
            uint32_t light=0;
            for(int y=15;y<h;y+=30)for(int x=15;x<w;x+=30)light+=base[y*stride+x];
            CVPixelBufferUnlockBaseAddress(pixels,kCVPixelBufferLock_ReadOnly);
            [pts addObject:@[@(current),@(llround((stamp-started)*1.e6)),@(light)]];
            if(current<0||current>=n)fail(@"invalid presentation clock");
            seen[(NSUInteger)current]=@YES;
            last=current;
            prev=stamp;
            if((current+1)%750==0){printf("frame=%lld count=%lu seconds=%.3f\n",current,(unsigned long)pts.count,stamp-started);fflush(stdout);}
        }else repeats++;
        CVPixelBufferRelease(pixels);
    }
}
static void finish(void){
    double end=now();
    [player removeTimeObserver:observer];
    NSMutableArray *missing=[NSMutableArray array];
    for(int j=0;j<n;j++)if(![seen[j]boolValue])[missing addObject:@(j)];
    NSDictionary *log=@{@"input":name,@"rate":@(requested),@"muted":@(player.isMuted),
        @"method":@"AVPlayerItemVideoOutput on the live player timeline. Buffer timestamps and a sparse sample of actual decoded Y. Not a measurement of a physical screen.",
        @"w":@(w),@"h":@(h),@"expected":@(n),@"count":@(pts.count),@"missing":missing,@"discontinuities":@(misses),
        @"noImage":@(empty),@"duplicateNotices":@(repeats),@"stallEvents":@(stalls),@"callbacks":@(callbacks),
        @"elapsed":@(end-started),@"mediaDuration":@(CMTimeGetSeconds(item.duration)),
        @"largestObservedGapMs":@(1000.*biggest),@"timeToFirst":@(first-started),
        @"columns":@"mediaFrame, hostMicrosecondsFromStart, nv12YSamplesSum", @"readings":pts};
    NSError *issue=nil;
    NSData *data=[NSJSONSerialization dataWithJSONObject:log options:0 error:&issue];
    if(!data||![data writeToFile:out options:NSDataWritingWithoutOverwriting error:&issue])fail(issue.description);
    printf("end %s rate %.1f: %lu of %lld frames, %lu skipped, %lld stalls, %.3f s, largest delivery gap %.2f ms\n",name.UTF8String,requested,(unsigned long)pts.count,n,(unsigned long)missing.count,stalls,end-started,biggest*1000.);
    exit(missing.count||misses||stalls||pts.count!=n?12:0);
}
@interface Readiness:NSObject
@property(copy) dispatch_block_t start;
@end
static Readiness *preparation;
@implementation Readiness
-(void)observeValueForKeyPath:(NSString*)key ofObject:(id)object change:(NSDictionary*)update context:(void*)unused{
    dispatch_async(dispatch_get_main_queue(),^{
        if(player.status==AVPlayerStatusFailed||item.status==AVPlayerItemStatusFailed)fail(item.error.description?:player.error.description);
        if(!preparation.start||player.status!=AVPlayerStatusReadyToPlay||item.status!=AVPlayerItemStatusReadyToPlay)return;
        dispatch_block_t action=preparation.start;
        preparation.start=nil;
        action();
    });
}
@end
int main(int argc,char**argv){
    @autoreleasepool {
        if(argc!=4)return 2;
        name=[NSString stringWithUTF8String:argv[1]];
        out=[NSString stringWithUTF8String:argv[2]];
        requested=atof(argv[3]);
        if(![name hasSuffix:@".mp4"]||[name hasPrefix:@"/"]||[name containsString:@".."]||
           ![out hasPrefix:@"evidence/"]||[out containsString:@".."]||[NSFileManager.defaultManager fileExistsAtPath:out]||(requested!=1&&requested!=.5))return 3;
        NSURL*url=[NSURL fileURLWithPath:name isDirectory:NO];
        item=[AVPlayerItem playerItemWithURL:url];
        item.canUseNetworkResourcesForLiveStreamingWhilePaused=NO;
        output=[[AVPlayerItemVideoOutput alloc]initWithPixelBufferAttributes:@{(NSString*)kCVPixelBufferPixelFormatTypeKey:@(kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange)}];
        output.suppressesPlayerRendering=YES;
        [item addOutput:output];
        player=[AVPlayer playerWithPlayerItem:item];
        player.muted=YES;
        player.volume=0;
        player.preventsDisplaySleepDuringVideoPlayback=NO;
        NSNotificationCenter *center=NSNotificationCenter.defaultCenter;
        endwatch=[center addObserverForName:AVPlayerItemDidPlayToEndTimeNotification object:item queue:NSOperationQueue.mainQueue usingBlock:^(NSNotification *q){finish();}];
        failwatch=[center addObserverForName:AVPlayerItemFailedToPlayToEndTimeNotification object:item queue:NSOperationQueue.mainQueue usingBlock:^(NSNotification *q){fail(q.description);}];
        stallwatch=[center addObserverForName:AVPlayerItemPlaybackStalledNotification object:item queue:NSOperationQueue.mainQueue usingBlock:^(NSNotification *q){stalls++;}];
        preparation=[Readiness new];
        preparation.start=^{
            [player prerollAtRate:requested completionHandler:^(BOOL ready){
                if(!ready)fail(@"preroll failed");
                dispatch_async(dispatch_get_main_queue(),^{
                    if(!CMTIME_IS_NUMERIC(item.duration))fail(@"no duration");
                    n=llround(30.*CMTimeGetSeconds(item.duration));
                    if(n<=0||n>3300)fail(@"choose a 30fps clip up to 110 seconds");
                    pts=[NSMutableArray array];
                    seen=[NSMutableArray array];
                    for(int i=0;i<n;i++)[seen addObject:@NO];
                    observer=[player addPeriodicTimeObserverForInterval:CMTimeMake(1,180) queue:dispatch_get_main_queue() usingBlock:^(CMTime t){tick(t);}];
                    started=now();
                    tick(kCMTimeZero);
                    [player playImmediatelyAtRate:requested];
                });
            }];
        };
        [player addObserver:preparation forKeyPath:@"status" options:NSKeyValueObservingOptionInitial|NSKeyValueObservingOptionNew context:nil];
        [item addObserver:preparation forKeyPath:@"status" options:NSKeyValueObservingOptionInitial|NSKeyValueObservingOptionNew context:nil];
        dispatch_after(dispatch_time(DISPATCH_TIME_NOW,250*NSEC_PER_SEC),dispatch_get_main_queue(),^{fail(@"not finished");});
        [NSRunLoop.mainRunLoop run];
    }
}
