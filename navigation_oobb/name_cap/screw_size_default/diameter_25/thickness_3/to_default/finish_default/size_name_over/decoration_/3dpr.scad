$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, -4.0]) {
			cylinder(h = 4, r = 13.5);
		}
	}
	union() {
		#translate(v = [0, 0, -4.0]) {
			cylinder(h = 3, r1 = 12.575, r2 = 12.425);
		}
	}
}
