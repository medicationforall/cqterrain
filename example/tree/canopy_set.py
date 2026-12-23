import cadquery as cq
from cqterrain.tree import Canopy

bp_canopy = Canopy()
bp_canopy.diameter = 40
bp_canopy.base_height = 10
bp_canopy.levels = (4,6,1)

#bp_canopy.diameter = 30
#bp_canopy.length = 30
##bp_canopy.levels = 4
#bp_canopy.seed = 'test2'
#bp_canopy.base_height = 5

#log('run loop')
seed_base = 'red'
ex_canopies = cq.Workplane("XY")
row = -1

for i in range(5):
    #try:
    bp_canopy.seed = f"{seed_base}_{i}"
    bp_canopy.diameter = 45 + (5 * i)
    bp_canopy.make()
    
    if i % 5 ==0:
        row += 1

    ex_canopy = bp_canopy.build()
    ex_canopies = ex_canopies.add(ex_canopy.translate((60*(i%5),60*row,0)))
    #except:
    #    print("An exception occurred") 
    
    
#show_object(ex_canopies.translate((0,60,0)))
cq.exporters.export(ex_canopies, 'stl/tree_canopy_set.stl')