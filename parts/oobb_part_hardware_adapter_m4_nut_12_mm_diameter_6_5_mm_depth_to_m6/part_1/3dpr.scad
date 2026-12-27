$fn=50;
translate([0, 0, 5]) rotate([180, 0, 0])
difference() {
    union() {
        cylinder(h=5, d=12);
        translate([0, 0, -1.5]) cylinder(h=1.5, d=5.75);
    }
    translate([0, 0, 1.6]) cylinder(h=3.4, r=4.2698, $fn=6);
    mirror([0, 0, 1]) union() {
    translate([-2.45, -3.67776, -1.61])
        cube([4.9, 7.35551, 0.21]);
    translate([-2.35, -2.35, -1.41])
        cube([4.7, 4.7, 0.21]);
    }
    translate([0, 0, -2.5]) cylinder(h=8.5, r=2.25);
}
