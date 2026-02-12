# zone_utils.py

def get_zone_boundaries(frame_width, zone_ratios):
    """
    แปลง zone_ratios → ขอบเขต x ของแต่ละโซน
    """
    boundaries = []
    x = 0

    for ratio in zone_ratios:
        w = int(frame_width * ratio)
        boundaries.append((x, x + w))
        x += w

    # กันกรณีเศษพิกเซลหลุด
    boundaries[-1] = (boundaries[-1][0], frame_width)

    return boundaries


def classify_zone(center_x, frame_width, zone_ratios):
    """
    บอกว่า center_x อยู่โซนไหน (อิงตาม ratio)
    """
    boundaries = get_zone_boundaries(frame_width, zone_ratios)

    for i, (x_start, x_end) in enumerate(boundaries):
        if x_start <= center_x < x_end:
            if i == 0:
                return "LEFT", (0, 255, 0)
            elif i == 1:
                return "CENTER", (0, 255, 255)
            else:
                return "RIGHT", (255, 0, 0)

    # fallback
    return "RIGHT", (255, 0, 0)
