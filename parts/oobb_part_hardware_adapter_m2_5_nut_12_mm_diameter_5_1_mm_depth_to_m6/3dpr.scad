$fn=50;
translate([0, 0, 3.6]) rotate([180, 0, 0])
difference() {
    union() {
        cylinder(h=3.6, d=12);
        translate([0, 0, -1.5]) cylinder(h=1.5, d=5.75);
    }
    translate([0, 0, 1.4]) cylinder(h=2.2, r=3.1158, $fn=6);
    mirror([0, 0, 1]) union() {
    translate([-1.75, -2.67836, -1.41])
        cube([3.5, 5.35672, 0.21]);
    translate([-1.65, -1.65, -1.21])
        cube([3.3, 3.3, 0.21]);
    }
    translate([0, 0, -2.5]) cylinder(h=7.1, r=1.55);
}
