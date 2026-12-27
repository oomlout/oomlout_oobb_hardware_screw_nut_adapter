$fn=50;
translate([0, 0, 3]) rotate([180, 0, 0])
difference() {
    union() {
        cylinder(h=3, d=12);
        translate([0, 0, -3]) cylinder(h=3, d=5.75);
    }
    translate([0, 0, 1.6]) cylinder(h=1.4, r1=1.55, r2=3.45);
    translate([0, 0, -4]) cylinder(h=8, r=1.55);
}
