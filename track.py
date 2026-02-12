import cv2
from ultralytics import YOLO

# โหลดโมเดล
model = YOLO("best (2).pt")  # เปลี่ยนเป็นโมเดลของคุณ

video_path = "WIN_20260127_10_44_25_Pro.mp4"
cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # TRACK (สำคัญ: persist=True)
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.6,
        iou=0.5,
        verbose=False
    )

    if results and results[0].boxes.id is not None:
        boxes = results[0].boxes

        for box, track_id in zip(boxes.xyxy, boxes.id):
            x1, y1, x2, y2 = map(int, box)
            track_id = int(track_id)

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            # วาด bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # แสดง ID
            cv2.putText(
                frame,
                f"ID {track_id}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # วาด center
            cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

    cv2.imshow("Pig Tracking (Debug)", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
