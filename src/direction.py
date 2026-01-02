def get_direction(x1, x2, frame_width):
    center_x = (x1 + x2) // 2

    if center_x < frame_width / 3:
        return "left"
    elif center_x > 2 * frame_width / 3:
        return "right"
    else:
        return "center"
