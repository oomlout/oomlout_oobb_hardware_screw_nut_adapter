$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, -4.0]) {
			cylinder(h = 4, r = 7.0);
		}
	}
	union() {
		#translate(v = [0, 0, -4.0]) {
			cylinder(h = 3, r1 = 6.075, r2 = 5.925);
		}
		translate(v = [0, -0.5, -0.5]) {
			linear_extrude(height = 0.5) {
				text(font = "Webdings", halign = "center", size = 11, text = "Y", valign = "center");
			}
		}
	}
}
