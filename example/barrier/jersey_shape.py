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

#show_object(result)
cq.exporters.export(result.extrude(1),'stl/barrier_jersey_shape.stl')