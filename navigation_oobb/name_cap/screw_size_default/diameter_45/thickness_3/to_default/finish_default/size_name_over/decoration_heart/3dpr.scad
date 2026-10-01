$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, -4.0]) {
			cylinder(h = 4, r = 23.5);
		}
	}
	union() {
		#translate(v = [0, 0, -4.0]) {
			cylinder(h = 3, r1 = 22.575, r2 = 22.425);
		}
		translate(v = [0, -0.5, -0.5]) {
			linear_extrude(height = 0.5) {
				text(font = "Webdings", halign = "center", size = 11, text = "Y", valign = "center");
			}
		}
	}
}
