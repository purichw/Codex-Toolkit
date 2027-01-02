"""Working shot from the miniature set. k=0..389 corresponds to master 600..989."""
import bpy
import pace
from studio import Palette
from espresso import Coffee, pottery
from capillary import Capillary
from collision import sample
from atelier import cafe
from quarter import City
from window import Portal
from microclimate import Arabica, Vapour
from exposure import install

def build(scene, camera, options):
    palette = Palette()
    cafe(palette)
    pottery(palette)
    fluid = Coffee(palette)
    rim = Capillary()
    plants = Arabica(palette)
    # Use the original native volume variant instead of an architecture-specific dylib.
    steam = Vapour(palette) if options['steam'] else None
    district = City(palette)
    trip = Portal(palette, scene, camera, district)
    if options['shutter']:
        install(scene,camera,fluid,district,trip,options['shutter'],options.get('selected'),
                options['all_keys'],options.get('cache_out'))

    def update(k):
        pace.now = k
        t, water = pace.shop(k), pace.fluid(k)
        scene.frame_set(k)
        fluid.set(water)
        rim.set(water)
        street = district.set(t)
        lens = trip.set(t)
        plants.set(pace.weather(k))
        if steam:
            steam.set(t)
        bpy.context.view_layer.update()
        return dict(liquid=water, contact_gap=float(sample(water)[-1]),
                    tram_angle=float(street['rail_angle']), carriage_z=float(street['quay']),
                    camera_clock=pace.camera(k), cup_clock=pace.cup(k),
                    target_distance=float(lens['dolly_m']))
    return update
