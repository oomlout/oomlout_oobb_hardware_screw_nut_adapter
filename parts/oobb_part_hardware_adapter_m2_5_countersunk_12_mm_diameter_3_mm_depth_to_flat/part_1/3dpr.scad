$fn=50;
difference() {
    cylinder(h=3, d=12);
    translate([0, 0, 1.6])
        cylinder(h=1.4, r1=1.55, r2=3.45);
    translate([0, 0, -1])
        cylinder(h=5, r=1.55);
}
