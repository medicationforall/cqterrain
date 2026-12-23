import cadquery as cq
from cqterrain.tree import Branches

bp_branch = Branches()
bp_branch.height = 30
bp_branch.taper = 25
bp_branch.seed = "test"
bp_branch.base_diameter = 30
bp_branch.inner_diameter= 10
bp_branch.inner_angle = 25

bp_branch.count = (5,10)
bp_branch.x_jiggle = (-2,2) 
bp_branch.y_jiggle = 0

bp_branch.make()

ex_branch = bp_branch.build()

#show_object(ex_branch)
cq.exporters.export(ex_branch, 'stl/tree_branches.stl')