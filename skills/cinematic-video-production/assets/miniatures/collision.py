"""Analytic impact and free-surface state, shared by the renderer and preflight."""
import os
import numpy as np
from math import cos,exp,atan2,hypot

def sm(a,b,t):
    u=min(1.,max(0.,(t-a)/(b-a)));return u*u*(3-2*u)
def gauss(a):return exp(-a*a)

# radial solve around the point of contact, far rim intersects a circular bowl
OX,OY=-.108,-.48759155
HIT=18
FLOOR=-.953
CONTACT=os.getenv("CONTACT","0")=="1"
THIN=CONTACT and os.getenv("THIN_CREMA","0")=="1"
# Distances in the oversized studio set. The retimed gravitational acceleration
# is chosen from the approach trajectory of the core, for both core and spray.
ACCEL=.00172
def axis(f):
    q=f-HIT
    r=.082-.0042*cos(.51*q)
    x=OX+q*.0012;y=OY+.00027*q
    z=.073-.049*q-.00086*q*q
    if CONTACT:
        # At t=0 the lower pole is tangent to the actual travelling surface.
        h0=float(boundary(0.,0.,HIT))
        z+=(.0778+h0-.073)*gauss(q/5.11)
    return x,y,z,r

def boundary(r,t,f):
    # Time-staggered damped impact, ejecta, collapse, the returning Worthington jet,
    # and outward waves with separate phase and group velocities. Distance in cup radii.
    q=f-HIT
    def g(s):return np.exp(-np.square(s))
    start=sm(0,3.34,q) if CONTACT else sm(-1.6,1.71,q)
    depth=gauss((q-4.1)/5.9)*start
    d=-.119*g(r/(.103+depth*.11))*depth
    cr=.142+.0068*q
    petals=.69+.08*np.sin(9*t+1.004)+.071*np.sin(14*t+1.53)+.092*np.sin(5*t+.612)+.067*np.sin(18*t-.073*q)
    rim=.012*np.sin(7*t-.076*q)+.006*np.sin(14*t+.33)
    swell=gauss((q-7.7)/6.68)*start
    crown=.207*g((r-cr+swell*rim)/(.043+.039*(1-swell)))*swell*petals
    crown+=.039*g((r-cr-.016+swell*rim)/.087)*swell
    recovery=.169*g(r/(.052+.03*gauss((q-17)/6)))*gauss((q-18)/5.3)
    if CONTACT and 6<q<42:
        # Returning fluid first fills the cavity. A thin, off-axis jet rises
        # from this broad shoulder. It necks below the leading drop, then falls
        # back a little to the right of the cavity as the next trough arrives.
        fill=sm(6.,13.,q)*sm(41.,32.,q)
        det=sm(14.1,18.8,q)
        dx=fill*(.002+.00142*(q-15.9))
        dy=fill*(.0009+.00063*(q-16.4))
        rr=np.sqrt((r*np.cos(t)-dx)**2+(r*np.sin(t)-dy)**2)
        throat=.038+(.019-.031*det)*gauss((q-18)/4.15)
        shoulder=.053*g(rr/.105)*gauss((q-16.9)/5.62)
        mouth=.128*np.exp(-np.power(rr/throat,2.44))*gauss((q-17.50)/4.23)
        recovery=recovery*(1-fill)+(shoulder+mouth)*fill
    recovery-=.045*g(r/.094)*gauss((q-28)/6.4)
    travel=.0355*q
    delta=r-travel
    if CONTACT:
        # Thinning of the upper film and asymmetric lobes. The crown has
        # a shower of locally raised tips before drops leave it. All vanish
        # into the ring wave long before the station comes into view.
        if 7<q<42:
            # Interference with the slower, returning ring shifts the phase
            # most when a crest reaches the shallow lip on the near side.
            rough=sm(7,17,q)*sm(41,32,q)*(1.-g(r/.29))
            delta=delta+rough*(.015*np.sin(4*t+.27*r)+.0084*np.cos(7*t+.33*r-.063*q)
                 +.0059*np.sin(13*t+.12*q)+.0036*np.cos(26*t+.75*r-.036*q))
        height=sm(1.37,5.93,q)*sm(17.26,10.03,q)
        lobes=(.43+.27*np.sin(9*t+1.004)+.21*np.sin(14*t+1.53)+.13*np.sin(5*t+.612))
        lip=g((r-cr+swell*rim)/.029)
        crown+=height*(.051*lip*lobes**3-.021*lip*(1.-lobes))
        crown+=.014*height*g((r-cr+swell*rim)/.052)*np.sin(23*t+.17*q)*np.cos(37*t-.07*q)
        if THIN and 0<q<19:
            # Stretch a continuous sheet between the fingers. The edge is
            # phase-locked to the meniscus from which capillary beads depart.
            # Blend back before the outgoing rings reach the station.
            amount=sm(0,2.9,q)*sm(19,10.75,q)
            u=r-cr+swell*rim
            a=.651+.41*(petals-.69)
            sheet=.161*g(u/(.0229+.027*(1-swell)))*swell*a
            sheet+=.038*g((u-.011)/.079)*swell
            sheet+=height*(.013*g(u/.019)*lobes**3-.006*lip*(1.-lobes))
            sheet+=.0023*height*g(u/.048)*np.sin(23*t+.17*q)*np.cos(37*t-.07*q)
            crown+=amount*(sheet-crown)
    wave=(.061*np.cos(delta*27+.203*q)*g((delta+.035)/.254)+.021*np.cos(delta*44+.35*q)*g((delta+.17)/.282))*sm(4,11,q)*exp(-.029*max(q,0))
    # A secondary front returns from the porcelain and decays on the way inward.
    x=OX+np.cos(t)*r;y=OY+np.sin(t)*r;rho=np.sqrt(x*x+y*y)
    bounce=delta+2*(.983-rho)
    reflected=.013*g(bounce/.29)*np.cos(31*bounce+.11*q)*sm(14,27,q)*exp(-.031*max(q-28,0))
    h=d+crown+recovery+wave+reflected
    # Continuously drifting surface, gentle detail even at the end.
    h+=.0021*np.sin(x*14+y*3-f*.104)*np.cos(y*14-f*.109)+.00092*np.sin(y*23.1-x*21-f*.18)
    h+=.0032*np.sin(rho*48-f*.36)*np.exp(-np.square((rho-.691)/.138))*sm(30,60,q)
    return h+.023*np.exp((np.minimum(rho,.991)-.989)*69)

def sample(f):
    x,y,z,r=axis(f)
    vertical_zone=float(boundary(hypot(x-OX,y-OY),atan2(y-OY,x-OX),f))
    return f,z-r,vertical_zone,z-r-vertical_zone
