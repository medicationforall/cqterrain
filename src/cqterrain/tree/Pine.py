import cadquery as cq
from cadqueryhelper import Base
from .Trunk import Trunk
from .Canopy import Canopy

class Pine(Base):
    def __init__(self):
        super().__init__()
        #parameters
        self.seed:str = 'test'

        #blueprints
        self.bp_trunk:Trunk = self.init_trunk()
        self.bp_canopy:Canopy = self.init_canopy()
        
        #shapes
        self.outline:cq.Workplane|None = None

    def init_trunk(self):
        bp_trunk = Trunk()
        bp_trunk.height = (30,100,5)
        bp_trunk.radius = (15,35)
        bp_trunk.mid_radius = (10,12)
        bp_trunk.count = (3,6)
        bp_trunk.x_jiggle = (-2,2)
        bp_trunk.y_jiggle = (-2,2)
        bp_trunk.stump_height = (5,10,1)
        bp_trunk.stump_taper= (5,20,1)
        
        bp_trunk.mid_height = (5,10,1)
        bp_trunk.mid_taper = 10
        bp_trunk.mid_twist = -20
        bp_trunk.body_twist = (-60,60,10)
        bp_trunk.min_radius = 10
        return bp_trunk

    def init_canopy(self):
        bp_canopy = Canopy()
        bp_canopy.diameter = 55#50 #55
        bp_canopy.levels  = (4,5,1)
        bp_canopy.base_height = 15
        return bp_canopy

        
    def make(self):
        super().make()

        #----
        #trunk
        bp_trunk = self.bp_trunk
        if self.seed:
            bp_trunk.seed = self.seed
        bp_trunk.make()
        

        #----
        #canopy
        bp_canopy = self.bp_canopy
        if self.seed:
            bp_canopy.seed = self.seed
        bp_canopy.make()
        
    def build_outline(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        if self.outline:
            part = part.add(self.outline)
        
        return part
        
    def build(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        z_translate = 0
        
        if self.bp_trunk:
            z_translate += self.bp_trunk.assigned_height
            trunk = self.bp_trunk.build()
            part = part.union(trunk)
            
        if self.bp_canopy:
            canopy = self.bp_canopy.build()
            
            part = part.union(canopy.translate((0,0,z_translate)))
        
        return part

    def build_plate(self)->cq.Workplane:
        super().build()
        
        part = cq.Workplane("XY")
        
        x_translate = 0
        
        if self.bp_trunk:
            x_translate += self.bp_trunk.assigned_diameter
            trunk = self.bp_trunk.build()
            part = part.union(trunk)
            
        if self.bp_canopy:
            canopy = self.bp_canopy.build_plate()
            
            part = part.union(canopy.translate((x_translate,0,0)))
        
        return part

    def build_assembly(self)->cq.Assembly:
        super().build()
        assembly = cq.Assembly()
        
        #part = cq.Workplane("XY")
        z_translate = 0
        
        if self.bp_trunk:
            z_translate += self.bp_trunk.assigned_height
            trunk = self.bp_trunk.build()
            #part = part.union(trunk)
            assembly.add(trunk, color=cq.Color("brown"), name="trunk")
            
        if self.bp_canopy:
            canopy = self.bp_canopy.build()
            
            #part = part.union(canopy.translate((0,0,z_translate)))
            assembly.add(canopy.translate((0,0,z_translate)), color=cq.Color("forestgreen"), name="canopy")
        
        return assembly