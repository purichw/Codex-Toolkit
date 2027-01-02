"""Continuous, shape-preserving Hermite clocks on the new negative. 0..179 then 180..389.
The physical drop, shop, tram, atmosphere and dolly have separate clocks.
Distances are evaluated in the original world units, never on rendered images.
"""
from bisect import bisect_right
def ramp(keys,t):
    x,y=zip(*keys)
    h=[b-a for a,b in zip(x,x[1:])]
    vel=[(b-a)/d for a,b,d in zip(y,y[1:],h)]
    i=max(0,min(len(x)-2,bisect_right(x,t)-1))
    def slope(j):
        if j==0:return vel[0]
        if j>=len(vel):return vel[-1]
        a,b=vel[j-1:j+1]
        if a*b<=0:return 0
        p,q=2*h[j]+h[j-1],h[j]+2*h[j-1]
        return (p+q)/(p/a+q/b)
    u=max(0.,min(1.,(t-x[i])/h[i]))
    return y[i]+(y[i+1]-y[i])*u*u*(3-2*u)+h[i]*u*(1-u)*((1-u)*slope(i)-u*slope(i+1))
def shop(t):
    return ramp([(-2,-.25),(0,0),(17,2.55),(36,10.4),(50,18),(62,22.5),(92,26.9),(109,29.9),(146,45),(180,57),(229,75.6),(249,80),(277,90),(290,94),(317,97.48),(332,100),(347,104.6),(371,112.7),(389,119),(391,119.58)],t)
def fluid(t):
    return ramp([(-2,-.25),(0,0),(17,2.55),(36,10.4),(50,18),(58,22.14),(76,27.8),(95,35.2),(125,44),(180,57),(229,75.6),(290,94),(389,134),(391,135)],t)
def camera(t):
    return ramp([(-2,-.25),(0,0),(17,2.55),(36,10.4),(50,18),(74,26.2),(100,33.3),(136,43.5),(165,52),(180,57),(222,72.5),(243,79),(266,86.7),(285,93.1),(293,94),(314,94),(332,100),(347,104.6),(371,112.7),(389,119),(391,119.58)],t)
def cup(t):
    return ramp([(0,0),(110,29.9),(146,45),(180,57),(231,77),(256,86),(277,94),(309,97.5),(332,100),(389,119)],t)
def weather(t):return t*.688
def road(t):
    return shop(t) + 6.2*max(0,min(1,(t-280)/53))**2*(3-2*max(0,min(1,(t-280)/53)))
def train_d(t):
    f=shop(t)
    def area(q,span):
        u=max(0.,min(1.,q/span))
        return span*(u**3-.5*u**4)+max(q-span,0.)
    return 2.911975176468+.0623*(area(f-48,14)-area(f-77,17)-30.5)+.0574*area(f-100,13)
def swing(freq,loss):
    p=q=0.;r=[];dt=1/240
    for i in range(8*394):
        t=i/8-1
        acc=(train_d(t+.25)+train_d(t-.25)-2*train_d(t))*14400.
        r.append(p)
        from math import sin,cos
        q-=dt*(freq*freq*(sin(p)+acc*cos(p)/9.81)+2*loss*freq*q)
        p+=q*dt
    return r
now=0.
