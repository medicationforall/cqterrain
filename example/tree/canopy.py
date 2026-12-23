import cadquery as cq
from cqterrain.tree import Canopy

bp_canopy = Canopy()
bp_canopy.seed = 'test'
bp_canopy.diameter = 40
bp_canopy.inner_diameter_cut = -15
bp_canopy.base_height = 10
bp_canopy.base_taper = 20
bp_canopy.diameter_multiplier = -3
bp_canopy.height_multiplier = 1
bp_canopy.taper_multiplier = 2
bp_canopy.count = 8
bp_canopy.render_top = True
   
bp_canopy.levels  = 4
bp_canopy.layer_rotate = 40

bp_canopy.render_top = True

bp_canopy.make()

ex_canopy = bp_canopy.build()

#show_object(ex_canopy)
cq.exporters.export(ex_canopy, 'stl/tree_canopy.stl')