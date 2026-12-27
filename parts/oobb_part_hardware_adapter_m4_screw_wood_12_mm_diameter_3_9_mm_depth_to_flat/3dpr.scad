$fn=50;
difference() {
    cylinder(h=3.9, d=12);
    translate([0, 0, 0])
        cylinder(h=3.9, r1=2.875, r2=5.4);
    translate([0, 0, -1])
        cylinder(h=5.9, r=2.875);
}
