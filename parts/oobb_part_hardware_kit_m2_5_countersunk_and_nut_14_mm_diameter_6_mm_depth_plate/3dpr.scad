translate([-10,10,0]) {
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
}
translate([10,10,0]) {
$fn=50;
translate([0, 0, 3.6]) rotate([180, 0, 0])
difference() {
    union() {
        cylinder(h=3.6, d=12);
    }
    translate([0, 0, 1.4]) cylinder(h=2.2, r=3.1158, $fn=6);
    mirror([0, 0, 1]) union() {
    translate([-1.75, -2.67836, -1.41])
        cube([3.5, 5.35672, 0.21]);
    translate([-1.65, -1.65, -1.21])
        cube([3.3, 3.3, 0.21]);
    }
    translate([0, 0, -1]) cylinder(h=5.6, r=1.55);
}
}
translate([-10,-10,0]) {
$fn=50;
difference() {
    cylinder(h=4, d=14);
    translate([0, 0, 1])
        cylinder(h=3, r1=5.925, r2=6.075);
}
}
translate([10,-10,0]) {
$fn=50;
difference() {
    cylinder(h=4, d=14);
    translate([0, 0, 1])
        cylinder(h=3, r1=5.925, r2=6.075);
}
}
