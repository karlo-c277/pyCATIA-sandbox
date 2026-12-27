def modelTheModel(part, partName):
    xy_plane = part.origin_elements.plane_xy
    geo_set = part.hybrid_bodies.add()
    geo_set.name = 'GeoSet_1'
    sketch = geo_set.hybrid_sketches.add(xy_plane)
    factory_2D = sketch.open_edition()
    factory_2D.create_line(0, 0, 10, 0)
    sketch.close_edition()
    part.update()
