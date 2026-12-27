$fn=50;
difference() {
    cylinder(h=3, d=12);
    translate([0, 0, 0])
        cylinder(h=3, r1=2.125, r2=3.75);
    translate([0, 0, -1])
        cylinder(h=5, r=2.125);
}
