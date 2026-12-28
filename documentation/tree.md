# Tree Documentation

## Index
* [Canopy](#canopy)
* [Pine](#pine)
* [Branches](#branches)
* [Trunk](#trunk)

---

## Canopy
Creates an abstract pinelike canopy.
Builder class inherits from [cadqueryhelper base](https://github.com/medicationforall/cadqueryhelper/blob/main/src/cadqueryhelper/Base.py). 

### parameters
* seed: str - determines psuedo random pattern
* diameter: float
* inner_diameter_cut: float
* base_height: float
* base_taper: float
* diameter_multiplier: float
* height_multiplier: float
* taper_multiplier: float
* count: tuple[int, int] | int
* render_top: bool
* levels: int | tuple[int, int, int] - The number to branch layers
* layer_rotate: float
* plate_translate_x: float|none - Defaults to using diameter if this value is not set.

### blueprints
* bp_branches: [Branches](#branches)
* bp_top_branch: [Branches](#branches)

### build_outline
* `build_outline() -> cq.Workplane`

### build
* `build() -> cq.Workplane`

### build plate
Generates a plate with the branch layers separated for printing
* `build_plate() -> cq.Workplane`

``` python
import cadquery as cq
from cqterrain.tree import Canopy

bp_canopy = Canopy()
bp_canopy.seed = 'test'
bp_canopy.diameter = 40
bp_canopy.inner_diameter_cut = -15
bp_canopy.base_height = 10
bp_canopy.base_taper = 20
bp_canopy.diameter_multiplier = -3
bp_canopy.height_multiplier = 1
bp_canopy.taper_multiplier = 2
bp_canopy.count = 8
bp_canopy.render_top = True
   
bp_canopy.levels  = 4
bp_canopy.layer_rotate = 40

bp_canopy.render_top = True

bp_canopy.make()

ex_canopy = bp_canopy.build()

show_object(ex_canopy)
```

![](image/tree/01.png)

* [source](../src/cqterrain/tree/Canopy.py)
* [example](../example/tree/canopy.py)
* [stl](../stl/tree_canopy.stl)



## Canopy Set Example
``` python
import cadquery as cq
from cqterrain.tree import Canopy

bp_canopy = Canopy()
bp_canopy.diameter = 40
bp_canopy.base_height = 10
bp_canopy.levels = (4,6,1)

seed_base = 'red'
ex_canopies = cq.Workplane("XY")
row = -1

for i in range(5):
    bp_canopy.seed = f"{seed_base}_{i}"
    bp_canopy.diameter = 45 + (5 * i)
    bp_canopy.make()
    
    if i % 5 ==0:
        row += 1

    ex_canopy = bp_canopy.build()
    ex_canopies = ex_canopies.add(ex_canopy.translate((60*(i%5),60*row,0)))

show_object(ex_canopies.translate((0,60,0)))
```
![](image/tree/05.png)

* [example](../example/tree/canopy_set.py)
* [stl](../stl/tree_canopy_set.stl)


---

## Pine
Orchestrator class that contains builder classes for the [canopy](#canopy) and [trunk](#trunk).

### parameters
* seed: str

### blueprints
* bp_trunk: [Trunk](#trunk)
  * assigned_height is a required property
  * assigned diameter is a required property
* bp_canopy: [Canopy](#canopy)
  * build_plate is a required method

### build_outline
* `build_outline() -> cq.Workplane`

### build
* `build() -> cq.Workplane`

### build_assembly
* `build_assembly() -> cq.Assembly`

``` python
import cadquery as cq
from cqterrain.tree import Pine

bp_pine = Pine()
bp_pine.seed = "skate_0"
bp_pine.make()

ex_pine = bp_pine.build()

show_object(ex_pine)
```

![](image/tree/02.png)

* [source](../src/cqterrain/tree/Pine.py)
* [example](../example/tree/pine.py)
* [stl](../stl/tree_pine.stl)


### Pine Set Example
``` python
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
        
        
show_object(ex_pines.translate((0,60,0)))
```

![](image/tree/06.png)

* [example](../example/tree/pine_set.py)
* [stl](../stl/tree_pine_set.stl)

### Pine Plate Example
``` python
import cadquery as cq
from cqterrain.tree import Pine

bp_pine = Pine()
bp_pine.seed = "skate_0"
bp_pine.make()

ex_pine = bp_pine.build_plate()

show_object(ex_pine)
```

![](image/tree/08.png)

* [example](../example/tree/pine_plate.py)
* [stl](../stl/tree_pine_plate.stl)

---

## Branches
Individual Pine line branch layer. Builder class that inherits from [cadqueryhelper base](https://github.com/medicationforall/cadqueryhelper/blob/main/src/cadqueryhelper/Base.py). The pattern itself is build [damage Blast](./damage.md#blast)

### parameters
* height: float
* taper: float
* seed: str
* base_diameter: int | tuple[int, int]
* inner_diameter: int | tuple[int, int]
* inner_angle: float
* count: int | tuple[int, int]
* x_jiggle: int | tuple[int, int]
* y_jiggle: int | tuple[int, int]

### build_outline
* `build_outline() -> cq.Workplane`

### build
* `build() -> cq.Workplane`

``` python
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

show_object(ex_branch)
```

![](image/tree/03.png)

* [source](../src/cqterrain/tree/Branches.py)
* [example](../example/tree/branches.py)
* [stl](../stl/tree_branches.stl)

---

## Trunk
Creates a stylized twisted trunk. Builder class that inherits from [cadqueryhelper base](https://github.com/medicationforall/cadqueryhelper/blob/main/src/cadqueryhelper/Base.py). The pattern itself is build [damage Blast](./damage.md#blast)

### parameters
* height: float | tuple[float, float, float]
* radius: int | tuple[int, int]
* mid_radius: int | tuple[int, int]
* min_radius: int | tuple[int, int]
* assigned_height: float
* assigned_diameter: float
* seed: str
* count: int | tuple[int, int]
* x_jiggle: int | tuple[int, int]
* y_jiggle: int | tuple[int, int]
* stump_height: float | tuple[float, float, float]
* stump_taper: int | tuple[int, int, int]
* stump_twist: int | tuple[int, int, int]
* mid_height: float | tuple[float, float, float]
* mid_taper: float | tuple[float, float, float]
* mid_twist: float | tuple[float, float, float]
* body_twist: float | tuple[float, float, float]
* cylinder_radius: float

### build_outline
* `build_outline() -> cq.Workplane`

### build
* `build() -> cq.Workplane`

``` python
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

show_object(ex_trunk)
```

![](image/tree/04.png)

* [source](../src/cqterrain/tree/Trunk.py)
* [example](../example/tree/trunk.py)
* [stl](../stl/tree_trunk.stl)


### Trunk Set Example
``` python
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
        
        
show_object(ex_pines.translate((0,60,0)))
```

![](image/tree/06.png)

* [example](../example/tree/pine_set.py)
* [stl](../stl/tree_pine_set.stl)