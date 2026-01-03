# OBJECT_WIDTHS_CM = {
#     "person": 45,
#     "car": 180
# }

# FOCAL_LENGTH = 650  # heuristic calibration

# def estimate_distance(pixel_width, label):
#     if pixel_width <= 0:
#         return None

#     real_width = OBJECT_WIDTHS_CM.get(label, 45)
#     return int((real_width * FOCAL_LENGTH) / pixel_width)

OBJECT_WIDTHS_CM = {
    "person": 45,
    "car": 180,
    "chair": 45
}

FOCAL_LENGTH = 650

def estimate_distance(pixel_width, label):
    if pixel_width <= 0:
        return None
    real_width = OBJECT_WIDTHS_CM.get(label, 45)
    return int((real_width * FOCAL_LENGTH) / pixel_width)

def distance_bucket(distance_cm):
    if distance_cm is None:
        return None
    if distance_cm < 100:
        return "very close"
    elif distance_cm < 250:
        return "near"
    else:
        return "far"
