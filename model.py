def modelTheModel(part, partName):
    def line(horizontal_start, vertical_start, horizontal_end, vertical_end):
        return factory_2D.create_line(horizontal_start, vertical_start, horizontal_end, vertical_end)
    xy_plane = part.origin_elements.plane_xy
    geo_set = part.hybrid_bodies.add()
    geo_set.name = 'GeoSet_1'
    sketch = geo_set.hybrid_sketches.add(xy_plane)
    factory_2D = sketch.open_edition()


    line(0, 0, 78, 0)
    sketch.close_edition()
    part.update()
