$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, -4.0]) {
			cylinder(h = 4, r = 11.0);
		}
	}
	union() {
		#translate(v = [0, 0, -4.0]) {
			cylinder(h = 3, r1 = 10.075, r2 = 9.925);
		}
	}
}
