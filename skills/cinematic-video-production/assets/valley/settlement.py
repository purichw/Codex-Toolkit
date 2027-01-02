"""The settlement has a water court, stepped homes and a lamp road per catchment."""
from math import pi, sin, cos, hypot
from pathlib import Path
import json, sys, heapq
import cv2
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ground import Ground, rectangle


def district(axis, x, y, z, rock, box, beam, lathe, band, turret, mesh, grid):
    """Place on the actual triangles, grade before measuring, recheck after all edits."""
    rng = np.random.default_rng(7412)
    geo = Ground(axis,axis,z)
    road = np.zeros_like(z)
    contact = np.ones_like(z)
    planted = np.zeros_like(z)
    up = np.array((0.,0.,1.))
    records = []
    homes, courts, shrubs = [], [], []
    def region(a,b,r):
        i,j = np.searchsorted(axis,[a-r,a+r])
        k,l = np.searchsorted(axis,[b-r,b+r])
        return np.s_[k:l,i:j]
    def block(cx,cy,w,d,ang,margin):
        c,s = cos(ang),sin(ang)
        q = region(cx,cy,hypot(w,d)/2+margin+.7)
        xx,yy = x[q]-cx,y[q]-cy
        dx = np.abs(xx*c+yy*s)-w/2
        dy = np.abs(yy*c-xx*s)-d/2
        return q,np.hypot(np.maximum(dx,0),np.maximum(dy,0))
    def grade(cx,cy,w,d,ang,grade_limit):
        q,distance = block(cx,cy,w,d,ang,1.9)
        mask = distance<.28
        if not mask.any() or np.any(planted[q][distance<.57]): return False
        h = z[q][mask]
        if np.ptp(h)>grade_limit: return False
        target = np.median(h)
        t = np.clip((distance-.10)/1.78,0.,1.)
        amount = (1.-t*t*(3.-2.*t))*np.where(planted[q],0.,.88)
        z[q] += (target-z[q])*amount
        contact[q] *= 1.-.78*np.exp(-1.66*distance)
        planted[q][distance<.47] = 1
        return True

    # Start in the lee. Keep a civic square and two walkable side lanes open.
    seeds = [(-63,24),(-79,-39),(-126,-88),(64,46),(97,-36),(69,-77),
             (24,96),(-26,-104),(-67,116),(125,155),(-145,126),(38,200),
             (28,-157),(171,11),(-141,173),(173,170),(-112,-139),(73,144)]
    for j,(a,b) in enumerate(seeds):
        candidates = []
        for u in range(-15,16,3):
            for v in range(-15,16,3):
                q = region(a+u,b+v,6)
                cost = .098*hypot(u,v)+np.std(z[q])+3*np.mean(rock[q])
                candidates.append((cost,a+u,b+v))
        for _,cx,cy in sorted(candidates):
            if grade(cx,cy,5.9,5.9,0,3.2): break
        else: continue
        angle = rng.uniform(-.54,.56)
        courts.append((cx,cy,angle,j))
        for i in range(-3,4):
            for k in range(-2,3):
                if (abs(i)<2 and abs(k)<1) or (i==0 and k<0): continue
                if (abs(i)+abs(k)>3 and rng.random()<.41): continue
                xx,yy = i*5.45+rng.uniform(-.5,.5), k*5.9+rng.uniform(-.7,.65)
                yaw = angle+.019*xx+rng.uniform(-.12,.12)
                a = cx+xx*cos(angle)-yy*sin(angle)
                b = cy+xx*sin(angle)+yy*cos(angle)+.005*xx*xx
                w,d = rng.uniform(2.3,4.05),rng.uniform(2.5,4.1)
                if grade(a,b,w+.28,d+.28,yaw,2.1):
                    homes.append((a,b,w,d,yaw,rng.uniform(2.6,4.85),j))
        for k in range(28):
            ang = rng.random()*2*pi
            r = rng.uniform(4,24)
            a,b = cx+r*cos(ang),cy+r*sin(ang)
            q = region(a,b,.79)
            if np.any(planted[q]) or np.ptp(z[q])>1.: continue
            shrubs.append((a,b,rng.uniform(1.7,5.2)))
            planted[q] = 1
            contact[q] *= .63

    # Least-cost lanes over a coarse copy of the true relief. Share trunks,
    # penalise cliffs, and lay a chalk verge on the undisturbed road surface.
    axis2 = np.arange(-222.,223.,2.)
    coarse = np.searchsorted(axis,axis2)
    H = z[np.ix_(coarse,coarse)].astype(float)
    busy = planted[np.ix_(coarse,coarse)].astype(float)
    size=len(H)
    mid = size//2
    queue = [(0.,mid,mid)]
    costs = np.full_like(H,np.inf)
    costs[mid,mid]=0.
    back = {}
    moves = [(i,j,hypot(i,j)) for i in (-1,0,1) for j in (-1,0,1) if i or j]
    while queue:
        dist,i,j=heapq.heappop(queue)
        if dist>costs[i,j]: continue
        for di,dj,w in moves:
            a,b=i+di,j+dj
            if min(a,b)<0 or max(a,b)>=size: continue
            climb = (H[i,j]-H[a,b])/w
            d = dist+w*(1.+climb*climb*2.5+busy[a,b]*2.6)
            if d<costs[a,b]:
                costs[a,b] = d
                back[(a,b)]=(i,j)
                heapq.heappush(queue,(d,a,b))
    flags = set()
    for cx,cy,angle,j in courts:
        rc = (round(cy/2)+mid,round(cx/2)+mid)
        pts = []
        while rc in back:
            i,k=rc
            pts.append((axis2[k],axis2[i]))
            rc=back[rc]
        if len(pts)<2: continue
        for q in range(2):
            xy = np.array(pts)
            xy[1:-1]=.24*(xy[2:]+xy[:-2])+.52*xy[1:-1]
            pts = xy
        rr = np.interp(pts,axis,np.arange(len(axis))).round().astype(np.int32)
        cv2.polylines(road,[rr],False,1.,2)
        for a,b in pts[2::4]:
            if hypot(a,b)>27 and all(hypot(a-x0,b-y0)>5 for x0,y0 in flags):
                flags.add((a,b))
    road = cv2.GaussianBlur(road,(0,0),.96)
    road *= (1.-planted)
    for a,b,angle,j in courts:
        q = region(a,b,10)
        rr = np.hypot(x[q]-a,y[q]-b)
        road[q] = np.maximum(road[q],.62*np.exp(-((rr-4.21)/.62)**2))
    for a,b in sorted(flags):
        if np.any(planted[region(a,b,.69)]): continue
        p = np.array([a,b,geo.at(a,b)])
        box(p+.25*up,[.19,0,0],[0,.19,0],1.05*up,3)
        band(.72,.15,.29,7,p,s=8,seed=len(records)+a)
        band(1.,.21,.075,3,p,s=8)
    def foundation(cx,cy,w,d,yaw,name):
        outline = rectangle(cx,cy,w,d,yaw)
        lo,hi = geo.bounds(outline)
        floor,bottom = hi+.12,lo-.27
        result = geo.inspect(outline,bottom,floor)
        result.update(kind=name,xy=[cx,cy],bottom=bottom,floor=floor)
        records.append(result)
        if not result['supported'] or result['relief']>1.26:
            raise ValueError('move or terrace lot '+str(result))
        u = np.array([cos(yaw),sin(yaw),0])
        v = np.array([-sin(yaw),cos(yaw),0])
        p = np.array([cx,cy,floor])
        box(p+(bottom-floor)*.5*up,w*u,d*v,(floor-bottom)*up,13)
        return p,u,v
    for cx,cy,angle,j in courts:
        p,u,v=foundation(cx,cy,5.9,5.9,0.,'court')
        box(p+.27*up,5.6*u,5.6*v,.57*up,0)
        box(p+.58*up,5.9*u,5.9*v,.19*up,4)
        turret(cx,cy,p[2]+.62,1.81,7.6+(j%4)*.71)
        for side in [-1,1]:
            for s in [-1,1]:
                band(.64,.2,1.56,1,p+side*2.5*u+2.5*s*v,s=8)
                band(2.2,.28,.36,14,p+side*2.5*u+2.5*s*v,s=8,seed=j+s)
    for i,(a,b,w,d,yaw,h,zone) in enumerate(homes):
        p,u,v = foundation(a,b,w+.28,d+.28,yaw,'house')
        box(p+.5*h*up,w*u,d*v,h*up,15,seed=i)
        box(p+.18*up,(w+.12)*u,(d+.12)*v,.38*up,13,seed=i)
        # Shaded lintels, inset glazing, a covered threshold and a roof parapet.
        box(p+(h-.14)*up,(w+.34)*u,(d+.34)*v,.25*up,13)
        box(p+h*up,(w+.42)*u,(d+.42)*v,.14*up,4)
        box(p+(h+.088)*up,(w-.22)*u,(d-.22)*v,.057*up,13)
        for side in [-1,1]:
            box(p+(h+.19)*up+.49*d*side*v,w*u,.13*v,.23*up,15,seed=i)
            box(p+(h+.19)*up+.49*w*side*u,.13*u,d*v,.23*up,15,seed=i)
        for j,(N,U,W,D) in enumerate(((-v,u,w,d),(-u,-v,d,w),(u,v,d,w),(v,-u,w,d))):
            c = p+N*(D/2+.026)
            # An occupied room, a shutter and a dark threshold read differently
            # from two bright square eyes over a rectangular glowing mouth.
            style = (i*7+j*3+zone)%5
            if style==0: offsets=(-.26,-.02,.22)
            elif style==1: offsets=(-.20,)
            elif style==2: offsets=(.11,.32)
            elif style==3: offsets=(-.31,-.11)
            else: offsets=(.015,)
            for k,dx in enumerate(offsets):
                ww = (min(.93,W*.36) if len(offsets)==1 else min(.59,W*.187))
                wh = .61 if style==2 else .98
                cc = c+W*dx*U+up*(h-1.13+.16*(style==4))
                if j==0 and h<3.839: continue
                box(cc,(ww+.14)*U,.10*N,(wh+.17)*up,13)
                box(cc+.045*N,ww*U,.048*N,wh*up,14,seed=43*i+j+k*.34)
                box(cc+.096*N+.51*wh*up,(ww+.32)*U,.34*N,.123*up,4)
                if len(offsets)==1:
                    box(cc+.11*N,.063*U,.12*N,wh*up,3)
                    box(cc+.113*N+.17*up,ww*U,.11*N,.055*up,3)
            if j==0:
                entry=c+W*(.13 if i%3==0 else -.102)*U
                box(entry+.928*up,.97*U,.116*N,1.89*up,3)
                box(entry+.94*up+.069*N,.74*U,.055*N,1.73*up,13,seed=i*29+13)
                box(entry+.119*N+1.61*up,.58*U,.093*N,.24*up,14,seed=37*i+.13)
                box(entry+.49*N+1.942*up,1.54*U,1.27*N,.096*up,16,seed=i)
                for s in [-1,1]:
                    box(entry+s*.68*U+N*.96+up,.078*U,.091*N,2.1*up,3)
                for k in range(3):
                    box(entry+(.2+k*.28)*N-up*(.29+.115*k),1.37*U,.37*N,.73*up,13)
            elif j==1 and style==4 and h>3.76:
                # Windward drying rack with a cloth over the balcony.
                box(c+.318*N+(h-1.81)*up,1.91*U,.69*N,.144*up,13)
                for t in [-.86,-.52,-.17,.17,.52,.86]:
                    box(c+.603*N+(h-1.41)*up+t*U,.075*U,.075*N,.78*up,3)
                box(c+.60*N+(h-.98)*up,1.93*U,.096*N,.114*up,13)
                box(c+.699*N+(h-1.55)*up,.78*U,.041*N,1.21*up,16,seed=i)
        if i%7==3:
            # A louvered wind catcher with open shadow beneath the cap.
            origin=p+.127*w*u-.18*d*v+h*up
            box(origin+.69*up,1.12*u,.97*v,1.34*up,15,seed=31+i)
            box(origin+1.69*up,.91*u,.86*v,.8*up,13)
            for s in [-1.,1.]:
                for t in [-1.,0.,1.]:
                    box(origin+.504*s*v+.496*t*u+1.67*up,.132*u,.119*v,1.14*up,4)
            box(origin+2.164*up,1.33*u,1.226*v,.24*up,15,seed=i)
        elif i%6==1:
            r=.38*min(d,w)
            lathe([(h+.09,r),(h+.4,r),(h+.71,.91*r),(h+1,.68*r),(h+1.26,.31*r),(h+1.37,0)],2,p,s=16)
            band(h+.36,r+.07,.084,1,p,s=16)
        elif i%3:
            a1=p+.26*w*u+.20*d*v
            box(a1+(h+.54)*up,.48*u,.48*v,.87*up,15,seed=i)
            box(a1+(h+.98)*up,.62*u,.62*v,.14*up,13)
    # Wind hits the tips first. The petiole stays attached through the whole shot.
    for j,(a,b,h) in enumerate(shrubs):
        p = np.array([a,b,geo.at(a,b)-.23])
        tilt = rng.uniform(-.18,.28)
        tip = p + up*h + np.array((h*tilt,.18,0))
        beam(p,tip,h*.047,13)
        ang = np.arange(11)[:,None]*2.3999+rng.random()
        t = np.linspace(0.,1.,6)[None,:]
        direction = np.stack((np.cos(ang),np.sin(ang),0*ang),2)
        side = np.stack((-np.sin(ang),np.cos(ang),0*ang),2)
        length = h*rng.uniform(.32,.66,(11,1))
        curve = (rng.uniform(.36,1.15,(11,1))*t-1.05*t**2)
        pos = tip + direction*(length*t)[:,:,None]+up*(length*curve)[:,:,None]
        width = np.sin(t*pi)**.62*h*.073
        wing = np.stack([pos-side*width[:,:,None],pos+side*width[:,:,None]],2)
        idx=grid(2,6).ravel()[None,:]+np.arange(11)[:,None]*12
        aux = np.broadcast_to(np.stack((t*t,np.sin(t*pi),t*0),2)[:,:,None],(11,6,2,3))
        mesh(wing,up,idx,17,5,j,aux.reshape(-1,3))
    if not courts or not homes: raise ValueError('empty plan, check the grade')
    report = dict(diagonal='x1,y0 to x0,y1',courts=len(courts),homes=len(homes),
                  palms=len(shrubs),checked=len(records),
                  max_gap=max(r['gap'] for r in records),
                  max_buried=max(r['buried'] for r in records),
                  max_relief=max(r['relief'] for r in records),foundations=records)
    with open('support.json','x',encoding='utf-8') as fp:
        json.dump(report,fp,indent=1,allow_nan=False)
    print('plan',len(courts),'courts',len(homes),'homes',len(shrubs),'palms')
    return road,contact,planted
