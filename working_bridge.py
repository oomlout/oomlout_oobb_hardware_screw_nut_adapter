def bridge(**kwargs):
    z = kwargs["z"]
    across_flats = kwargs["across_flats"]
    width = kwargs["width"]
    layer = kwargs.get("bridge_layer", 0.2)
    overhang = kwargs.get("overhang", True)
    if not overhang:
        return ""

    # Close the long sides first, then bridge across the narrower strip.
    length = across_flats - 0.04
    square = width - 0.2
    return f"""
    translate([-{width / 2:g}, -{length / 2:g}, {z - 0.01:g}])
        cube([{width:g}, {length:g}, {layer + 0.01:g}]);
    translate([-{square / 2:g}, -{square / 2:g}, {z + layer - 0.01:g}])
        cube([{square:g}, {square:g}, {layer + 0.01:g}]);"""
