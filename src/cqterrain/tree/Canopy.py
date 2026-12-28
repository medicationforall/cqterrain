import cadquery as cq
from cadqueryhelper import Base
from cqterrain import damage 
from numpy import arange
import random
from .Branches import Branches

def resolve_range_val(v)->int:
    if type(v) == tuple:
        range_values = arange(v[0],v[1]+v[2],v[2])
        v = random.choice(range_values)
    return v

class Canopy(Base):
    def __init__(self):
        super().__init__()
        #parameters
        self.seed:str = 'test'
        self.diameter:float = 40
        self.inner_diameter_cut:float = -15
        self.base_height:float = 10
        self.base_taper:float = 20
        self.diameter_multiplier:float = -3
        self.height_multiplier:float = 1
        self.taper_multiplier:float = 2
        self.count:tuple[int,int]|int  = 8
        self.render_top:bool = True
       
        self.levels:int|tuple[int,int,int]  = 4
        self.layer_rotate:float = 40

        self.plate_translate_x:float|None = None
        
        #blueprints
        self.bp_branches:Branches = self.init_branches()
        self.bp_top_branch:Branches = self.init_top_branches()
        
        #shapes
        self.outline:cq.Workplane|None = None
        self.canopy:cq.Workplane|None = None
        self.plate:cq.Workplane|None = None

    def init_branches(self):
        bp_branches = Branches()
        
        bp_branches.inner_angle = 25
        bp_branches.x_jiggle = (-2,2) 
        bp_branches.y_jiggle = 0
        return bp_branches

    def init_top_branches(self):
        bp_top_branches = Branches()
        
        bp_top_branches.taper = 35
        bp_top_branches.inner_angle = 25
        bp_top_branches.x_jiggle = (-2,2) 
        bp_top_branches.y_jiggle = 0

        return bp_top_branches
        
    def make_outline(self):
        length:float = 30
        width:float = 25
        height:float = 60
        
        outline = cq.Workplane("XY").box(
            length,
            width,
            height
        )
        
        self.outline = outline
        
    def make_canopy(self):
        #log('***************')
        #log('make canopy')
        canopy = cq.Workplane("XY")
        canopy_plate = cq.Workplane("XY")
        
        combined_height = 0
        
        levels = int(resolve_range_val(self.levels))

        plate_translate_x = self.diameter
        if self.plate_translate_x:
            plate_translate_x = self.plate_translate_x
        
        for i in range(levels):
            height = self.base_height+(i*self.height_multiplier)
            
            #log(height)
            base_diameter = self.diameter+(i*self.diameter_multiplier)
            inner_diameter = base_diameter + self.inner_diameter_cut
            
            try:
                if i == levels-1 and self.render_top:
                    #top
    
                        bp_branches = self.bp_top_branch
                        
                        bp_branches.seed = f"{self.seed}_{i}"
                        bp_branches.height = height*3
                        bp_branches.base_diameter= base_diameter
                        bp_branches.inner_diameter = inner_diameter
                        bp_branches.make()
                        cone = bp_branches.build()
    
                else:
                    bp_branches = self.bp_branches
                    bp_branches.seed = f"{self.seed}_{i}"
                    bp_branches.count = self.count
                    bp_branches.height = height
                    bp_branches.taper = self.base_taper+(i*self.taper_multiplier)
                    bp_branches.base_diameter= base_diameter
                    bp_branches.inner_diameter = inner_diameter
                    bp_branches.make()
                    cone = bp_branches.build()
                
            except Exception as e:
                print(f"An exception occurred making canopy branch:{i} {e}")
                print(f"""
    {bp_branches.seed=}
    {bp_branches.height=}
    {bp_branches.count=}
    {bp_branches.taper=}
    {bp_branches.base_diameter=}
    {bp_branches.inner_diameter=}
    {bp_branches.inner_angle=}
    {bp_branches.x_jiggle=}
    {bp_branches.y_jiggle=}
                    """)

            branches = cq.Workplane("XY").union(cone.rotate((0,0,1),(0,0,0),self.layer_rotate*i))
            
            #log(f'level {i} height {height}')
            
            canopy = canopy.union(branches.translate((0,0,combined_height)))
            canopy_plate = canopy_plate.union(branches.translate((plate_translate_x * i,0,0)))
            combined_height+= height-0
            
        self.canopy = canopy
        self.canopy_plate = canopy_plate
        self.combined_height = combined_height
        
         
    def make(self):
        super().make()
        self.make_outline()
        self.make_canopy()
        
    def build_outline(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.outline:
            part = part.union(self.outline)
        
        return part
        
    def build(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.canopy:
            part = part.union(self.canopy)
        
        return part

    def build_plate(self)->cq.Workplane:
        super().build()
        part = cq.Workplane("XY")

        if self.canopy_plate:
            part = part.union(self.canopy_plate)
        
        return part
    