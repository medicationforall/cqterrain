import cadquery as cq
from cqterrain.tree import Pine

bp_pine = Pine()
bp_pine.seed = "skate_0"
bp_pine.make()

ex_pine = bp_pine.build_plate()

#show_object(ex_pine)
cq.exporters.export(ex_pine, 'stl/tree_pine_plate.stl')