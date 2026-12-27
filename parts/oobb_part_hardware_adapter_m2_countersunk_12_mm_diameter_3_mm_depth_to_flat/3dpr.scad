$fn=50;
difference() {
    cylinder(h=3, d=12);
    translate([0, 0, 2.15])
        cylinder(h=0.85, r1=1.35, r2=3);
    translate([0, 0, -1])
        cylinder(h=5, r=1.35);
}
