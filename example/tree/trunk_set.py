import cadquery as cq
from cqterrain.tree import Trunk

bp_trunk = Trunk()
bp_trunk.height = (30,100,5)
bp_trunk.radius = (15,35)
bp_trunk.mid_radius = (10,12)
bp_trunk.min_radius = 10
bp_trunk.count = (3,6)
bp_trunk.x_jiggle = (-2,2)
bp_trunk.y_jiggle = (-2,2)
bp_trunk.stump_height = (5,10,1)
bp_trunk.stump_taper= (5,20,1)
bp_trunk.stump_twist= (-20,10,5)

bp_trunk.mid_height = (5,10,1)
bp_trunk.mid_taper = (10,25,5)
bp_trunk.mid_twist = (-25, 35, 5)
bp_trunk.body_twist = (-60,60,10)
bp_trunk.cylinder_radius = 5



bp_trunk.cylinder_radius = 5

seed_base = 'skate'
ex_trunks = cq.Workplane("XY")
row = -1

for i in range(10):
    try:
        bp_trunk.seed = f"{seed_base}_{i}"
        bp_trunk.make()
        
        if i % 5 ==0:
            row += 1
    
        ex_trunk = bp_trunk.build()
        ex_trunks = ex_trunks.union(ex_trunk.translate((60*(i%5),60*row,0)))
    except:
        log("An exception occurred") 
    
    
#show_object(ex_trunks.translate((0,50,0)))
cq.exporters.export(ex_trunks, 'stl/tree_trunk_set.stl')