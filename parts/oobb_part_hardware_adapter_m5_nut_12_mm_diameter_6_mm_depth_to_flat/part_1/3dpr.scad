$fn=50;
translate([0, 0, 6]) rotate([180, 0, 0])
difference() {
    union() {
        cylinder(h=6, d=12);
    }
    translate([0, 0, 1.8]) cylinder(h=4.2, r=4.8468, $fn=6);
    mirror([0, 0, 1]) union() {
    translate([-2.95, -4.17745, -1.81])
        cube([5.9, 8.3549, 0.21]);
    translate([-2.85, -2.85, -1.61])
        cube([5.7, 5.7, 0.21]);
    }
    translate([0, 0, -1]) cylinder(h=8, r=2.75);
}
