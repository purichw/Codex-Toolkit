"""Check sampled transforms in the alpine example, independent of video encoding."""
import hashlib, json, sys
from pathlib import Path
from math import sin, cos, hypot

if len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B source/assets/alpine/contact.py take')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'original'))
from span import Span
folder=Path(sys.argv[1])
job=json.loads((folder/'job.json').read_text())
rows=[json.loads(line) for line in (folder/'time.jsonl').read_text().splitlines()]
if [r['frame'] for r in rows]!=job['frames'] or not rows:
    raise ValueError('missing poses')
for name in ('shot.py','shot.json','span.py','escarpment.py'):
    path=root.parent/'original'/name
    if hashlib.sha256(path.read_bytes()).hexdigest()!=job['code'].get('original/'+name):
        raise ValueError('example source changed: '+name)

# Dimensions of this shot only. For other shots supply their real mounts,
# axle heights, collision envelopes, travel law and measured contacts.
end=3.77*(59/30-.105-.825/2)
def z(x):return 3.82-(.061+.014*end)*x+.0045*x*(x-end)
wire=Span((-3.,z(-3.)),(16.,z(16.)),.0045*19*19/4)
start=wire.carriage(0.,.792,.165,.163)
depth_error=wheel_error=rotation_error=0.
clearance=[]
for row in rows:
    k=row['frame']
    if row['world_frame']!=k or row['camera_frame']!=k:
        raise ValueError('use the moving, unlocked take')
    p=folder/f'f{k:05d}.png'
    if hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:
        raise ValueError('frame content changed')
    state=row['channels']
    a,b=state['wheel_centre']
    depth_error=max(depth_error,abs(hypot(b[0]-a[0],b[2]-a[2])-.792))
    for i,x in enumerate(state['contacts']):
        ax,ay,az=state['wheel_centre'][i]
        # Distance to the closest segment of the same 160-point line as Blender.
        shortest=float('inf')
        for j in range(159):
            u=-3+j*19/159
            dz=z(-3+(j+1)*19/159)-z(u)
            dx=19/159
            v=max(0.,min(1.,((ax-u)*dx+(az-z(u))*dz)/(dx*dx+dz*dz)))
            shortest=min(shortest,hypot(ax-u-v*dx,az-z(u)-v*dz,ay))
        wheel_error=max(wheel_error,abs(shortest-.165))
        actual=state['wheel_phase'][i]+state['parent_tilt']-start.pitch_y
        target=wire.rotate(start.contacts[i],x,.136,.029)
        rotation_error=max(rotation_error,abs(actual-target))
    # Conservative body and skid bounds at each saved pose, including handrails' deck cues.
    theta=state['tilt']
    if state['centre_x']-1.18*(cos(theta)+abs(sin(theta)))<.341:
        clearance.append((state['centre_z']-1.18*abs(sin(theta))-1.163*cos(theta)-.011,k))
report=dict(frames=len(rows),axle_spacing_error_m=depth_error,roller_distance_error_m=wheel_error,
            rotation_error_rad=rotation_error,lowest_box_clearance_m_and_frame=min(clearance,default=None),
            limitations='Two axles and the cabin box vs the deck only. No continuous collision test.')
print(json.dumps(report,indent=2))
if max(depth_error,wheel_error)>.0001 or rotation_error>.0001 or (clearance and min(clearance)[0]<=0):
    raise SystemExit('check the contact and clearance evidence before proceeding')
