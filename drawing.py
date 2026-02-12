import cv2
from zone_utils import get_zone_boundaries


def draw_bounding_box(frame, pig, color):
    cv2.rectangle(frame, pig["xyxy"][:2], pig["xyxy"][2:], color, 2)


def draw_spray_target(frame, zone_name, pig):
    cx, cy = pig["center"]

    cv2.circle(frame, (cx, cy), 7, (0, 0, 255), -1)
    cv2.putText(
        frame,
        f"{zone_name} SPRAY",
        (cx - 60, cy - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )


def draw_zone_lines(frame, frame_width, zone_ratios):
    """
    วาดเส้นแบ่งโซนตาม ratio เดียวกับ zone logic
    """
    h = frame.shape[0]
    boundaries = get_zone_boundaries(frame_width, zone_ratios)

    # วาดเฉพาะเส้นแบ่ง (ไม่วาดเส้นแรก)
    for x_start, _ in boundaries[1:]:
        cv2.line(frame, (x_start, 0), (x_start, h), (255, 255, 0), 2)


def draw_spray_status(frame, spray_state):
    y = 30
    for zone, state in spray_state.items():
        text = f"{zone}: {'SPRAY ON' if state else 'OFF'}"
        color = (0, 0, 255) if state else (200, 200, 200)

        cv2.putText(
            frame,
            text,
            (10, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )
        y += 30