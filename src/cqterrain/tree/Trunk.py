import cadquery as cq
from cadqueryhelper import Base
from cqterrain import damage
from numpy import arange
import random

def resolve_range_val(v)->int:
    if type(v) == tuple:
        range_values = arange(v[0],v[1]+v[2],v[2])
        v = random.choice(range_values)
    return v

class Trunk(Base):
    def __init__(self):
        super().__init__()
        #parameters
        self.height:float|tuple[float,float,float] = 35
        self.radius:int|tuple[int,int] = (30,50)
        self.mid_radius:int|tuple[int,int] = (10,12)
        self.min_radius:int|tuple[int,int] = (10,12)
        self.height:float|tuple[float,float,float] = 35
        self.assigned_height:float= None
        self.assigned_diameter:float = None
        
        self.seed:str = 'rest3'
        self.count:int|tuple[int,int] = (3,5)
        self.x_jiggle:int|tuple[int,int] = (-4,4)
        self.y_jiggle:int|tuple[int,int] = (-4,4)
        
        self.stump_height:float|tuple[float,float,float] = (5,10,1)
        self.stump_taper:int|tuple[int,int,int] = (5,20,1)
        self.stump_twist:int|tuple[int,int,int] = -20
        
        self.mid_height:float|tuple[float,float,float] = (5,10,1)
        self.mid_taper:float|tuple[float,float,float] = 14
        self.mid_twist:float|tuple[float,float,float] = -25
        
        self.body_twist:float|tuple[float,float,float] = -35
        self.cylinder_radius:float = 4
        #self.stump_taper:int|tuple[int,int,int] = (5,20,1)
        #self.stump_twist:int|tuple[int,int,int] = -20
        
        #shapes
        self.outline:cq.Workplane|None = None
        self.trunk:cq.Workplane|None = None
        
    def make_outline(self):
        outline = cq.Workplane("XY").box(
            self.assigned_diameter,
            self.assigned_diameter,
            self.assigned_height
        )
        
        self.outline = outline.translate((0,0,self.assigned_height/2))
        
    def make_trunk(self):
        
        if type(self.radius) == tuple:
            self.assigned_diameter = self.radius[1]*2
        else:
            self.assigned_diameter = self.radius*2
            

        trunk = cq.Workplane("XY")
        
        trunk_base = damage.blast(
            seed=self.seed,
            height=0,
            count = self.count,
            x_jiggle = self.x_jiggle, 
            y_jiggle = self.y_jiggle,
            ring_params = [
                {"radius":self.radius, "start_angle":0}, 
                {"radius":self.mid_radius,"start_angle":30},
                {"radius":self.min_radius,"start_angle":70}
            ]
        )
        
        #----------
        #stump
        stump_height = float(resolve_range_val(self.stump_height))
        stump_taper = float(resolve_range_val(self.stump_taper))
        stump_twist = float(resolve_range_val(self.stump_twist))
        
        if int(stump_twist) != 0:
            twist = trunk_base.twistExtrude(stump_height,stump_twist)
            taper = trunk_base.toPending().extrude(stump_height,taper = stump_taper)
            
            stump = (
                cq.Workplane("XY")
                .union(twist)
                .intersect(taper)
            ).translate((0,0,-stump_height))
        else:
            taper = trunk_base.extrude(stump_height,taper = stump_taper)
            stump = (
                cq.Workplane("XY")
                .union(taper)
            ).translate((0,0,-stump_height))
        
        #-----------
        #mid
        mid_height = float(resolve_range_val(self.mid_height))
        mid_taper = float(resolve_range_val(self.mid_taper))
        mid_twist = float(resolve_range_val(self.mid_twist))
        
        #log(f'{mid_twist=}')
        if int(mid_twist) != 0:
            stump_top_twist = stump.faces("Z").twistExtrude(mid_height,mid_twist)
            stump_top_extrude = stump.faces("Z").extrude(mid_height, taper = mid_taper)
            
            stump_top = (
                cq.Workplane("XY")
                .union(stump_top_extrude)
                .intersect(stump_top_twist)
            )
        else:
            stump_top_extrude = stump.faces("Z").extrude(mid_height, taper = mid_taper)
            stump_top = cq.Workplane("XY").union(stump_top_extrude)
            
        #-------------
        #Trunk Body
        height = float(resolve_range_val(self.height))
        #log(f'height is {height}')
        self.assigned_height = height
        
        body_twist = float(resolve_range_val(self.body_twist))
        #log(body_twist)
        
        if body_twist:
            trunk_body_greebled = stump_top.translate((0,0,-mid_height)).faces(">Z").twistExtrude(height-stump_height-mid_height, body_twist)
        else:
            trunk_body_greebled = stump_top.translate((0,0,-mid_height)).faces(">Z").extrude(height-stump_height-mid_height)
        
        trunk_body_greebled = trunk_body_greebled.translate((0,0,mid_height+stump_height))
        
        trunk_cylinder = cq.Workplane().cylinder(height,self.cylinder_radius).translate((0,0,height/2))
        trunk = (
            trunk
            .union(trunk_cylinder)
            .union(trunk_body_greebled)
        )
        
        self.trunk = trunk
        
        
    def make(self):
        super().make()
        self.make_trunk()
        self.make_outline()
        
    def build_outline(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.outline:
            part = part.union(self.outline)
        
        return part
        
    def build(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.trunk:
            part = part.union(self.trunk)
        
        return part