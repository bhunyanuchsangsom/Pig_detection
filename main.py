from ultralytics import YOLO
import cv2

from config import *
from detection import detect_pigs
from zone_utils import classify_zone
from logic import spray_logic
from drawing import draw_bounding_box, draw_spray_target, draw_zone_lines

# 🔧 กำหนดอัตราส่วนโซนที่เดียว
ZONE_RATIOS = [0.4, 0.2, 0.4]


def draw_spray_status(frame, spray_state):
    y = 30
    for zone, state in spray_state.items():
        text = f"{zone}: {'SPRAY' if state == 1 else 'OFF'}"
        color = (0, 0, 255) if state == 1 else (150, 150, 150)
        cv2.putText(
            frame, text, (10, y),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2
        )
        y += 30


def main():
    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(VIDEO_PATH)
    frame_id = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_id += 1
        h, w, _ = frame.shape
        annotated = frame.copy()

        pigs = detect_pigs(model, frame, CONF_THRES)

        zones = {"LEFT": [], "CENTER": [], "RIGHT": []}

        for pig in pigs:
            cx = pig["center"][0]

            # classify zone ด้วย ratio
            zone, color = classify_zone(cx, w, ZONE_RATIOS)

            zones[zone].append(pig)
            draw_bounding_box(annotated, pig, color)

        # logic การฉีด
        targets, spray_state = spray_logic(zones, frame_id)

        for zone, pig in targets.items():
            draw_spray_target(annotated, zone, pig)

        # วาดเส้นโซน (ratio เดียวกับ logic)
        draw_zone_lines(annotated, w, ZONE_RATIOS)

        # แสดงสถานะฉีดน้ำ
        draw_spray_status(annotated, spray_state)

        cv2.imshow(WINDOW_NAME, annotated)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
    
