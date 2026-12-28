# Barrier Documentation

## Index
* [Jersey Shape](#jersey-shape)

---

# Jersey Shape
## parameters

``` python
import cadquery as cq
from cqterrain.barrier import jersey_shape

result = jersey_shape(
    width = 10,
    height = 10,
    base_height = 2,
    middle_width_inset = -2,
    middle_height = 2,
    top_width_inset = -1
)

show_object(result)
```

![](image/barrier/01.png)

* [Code](../src/cqterrain/barrier/Barrier.py)
* [Example](../example/barrier/jersey_shape.py)
* [Stl](..stl/barrier_jersey_shape.stl)


---
## Jersey Barriers
![](image/barrier/08.png)

* [Code](../src/cqterrain/barrier/Barrier.py)
* [Example](../example/barrier/barrier_greebled.py)
* [Stl](..stl/barrier_detailed.stl)

