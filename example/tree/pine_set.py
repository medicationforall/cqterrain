import cadquery as cq
from cqterrain.tree import Pine

bp_pine = Pine()

seed_base = 'test'
ex_pines = cq.Workplane("XY")
row = -1
    
for i in range(10):
    try:
        bp_pine.seed = f"{seed_base}_{i}"
        bp_pine.make()
        
        if i % 5 ==0:
            row += 1
    
        ex_pine = bp_pine.build()
        ex_pines = ex_pines.add(ex_pine.translate((60*(i%5),60*row,0)))
    except:
        print("An exception occurred") 
        
        
#show_object(ex_pines.translate((0,60,0)))
cq.exporters.export(ex_pines, 'stl/tree_pine_set.stl')