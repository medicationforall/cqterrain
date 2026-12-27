import cadquery as cq
from cadqueryhelper import Base
from cqterrain import damage 

class Branches(Base):
    def __init__(self):
        super().__init__()
        #parameters
        self.height:float = 30
        self.taper:float = 25
        self.seed:str = "test"
        self.base_diameter:int|tuple[int,int] = 30
        self.inner_diameter:int|tuple[int,int] = 10
        self.inner_angle:float = 25
        
        self.count:int|tuple[int,int] = (5,10)
        self.x_jiggle:int|tuple[int,int] = (-2,2) 
        self.y_jiggle:int|tuple[int,int] = 0
        
        #shapes
        self.outline:cq.Workplane|None = None
        self.branches:cq.Workplane|None = None
        
    def make_outline(self):
        if type(self.base_diameter) == tuple:
            diameter = self.base_diameter[1]
        else:
            diameter = self.base_diameter
        
        outline = cq.Workplane("XY").box(
            diameter,
            diameter,
            self.height
        )
        
        self.outline = outline.translate((0,0,self.height/2))
        
    def make_branches(self):
        cone = damage.blast(
            seed=self.seed,
            height=0,
            count = self.count,
            x_jiggle = self.x_jiggle, 
            y_jiggle = self.y_jiggle,
            ring_params = [
                {"radius":(self.base_diameter)/2, "start_angle":0}, 
                {"radius":self.inner_diameter/2,"start_angle":self.inner_angle}
            ]
        )
        
        cone = cone.extrude(self.height, taper = self.taper)
        self.branches =  cone
        
        
    def make(self):
        super().make()
        self.make_outline()
        self.make_branches()
        
    def build_outline(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.outline:
            part = part.union(self.outline)
        
        return part
        
    def build(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.branches:
            #try:
            part = part.union(self.branches)
            #except Exception:
            #    part = part.add(self.branches)
        
        return part
