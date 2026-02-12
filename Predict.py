from ultralytics import YOLO
import cv2

model = YOLO("YOLOv8n.pt")

video_path = "WIN_20260127_10_44_25_Pro.mp4"
cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # detect ทีละเฟรม
    results = model(frame, conf=0.8)

    # วาด bounding box
    annotated_frame = results[0].plot()

    # แสดงผลเป็นวิดีโอ
    cv2.imshow("YOLO Video Detection", annotated_frame)

    # กด q เพื่อออก
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
