import cadquery as cq
from cqterrain.tree import Trunk

bp_trunk = Trunk()
bp_trunk.height = (30,50,1)
bp_trunk.radius = (15,35)
bp_trunk.mid_radius = (10,12)
bp_trunk.min_radius = 8
bp_trunk.seed = "trunk4"
bp_trunk.count = 4
bp_trunk.x_jiggle = (-2,3)
bp_trunk.y_jiggle = (-2,3)

bp_trunk.stump_height = 3
bp_trunk.stump_taper= 5
bp_trunk.stump_twist= (-20,10,5)

bp_trunk.mid_height = 5
bp_trunk.mid_taper = (10,25,5)
bp_trunk.mid_twist = (-25, 35, 5)
bp_trunk.cylinder_radius = 5

bp_trunk.make()

ex_trunk = bp_trunk.build()

#show_object(ex_trunk)

#ex_outline = bp_trunk.build_outline()
#show_object(ex_outline)

cq.exporters.export(ex_trunk, 'stl/tree_trunk.stl')