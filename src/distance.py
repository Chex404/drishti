OBJECT_WIDTHS_CM = {
    "person": 45,
    "car": 180
}

FOCAL_LENGTH = 650  # heuristic calibration

def estimate_distance(pixel_width, label):
    if pixel_width <= 0:
        return None

    real_width = OBJECT_WIDTHS_CM.get(label, 45)
    return int((real_width * FOCAL_LENGTH) / pixel_width)
