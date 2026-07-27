from ultralytics import YOLO
import cv2 as cv

model = YOLO("yolo11l.pt")

video_path = "./video.mp4"

cap = cv.VideoCapture(video_path)

ret, frame = cap.read()
if not ret:
    print("Error opening video")
    exit()

new_width = 360
new_height = 640

fps = cap.get(cv.CAP_PROP_FPS)

out = cv.VideoWriter(
    "./output_video.mp4",
    cv.VideoWriter_fourcc(*"mp4v"),
    fps,
    (new_width, new_height)
)

while ret:

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        classes=[0, 16],
        conf=0.5,
        verbose=False
    )

    annotated_frame = results[0].plot()
    annotated_frame = cv.resize(annotated_frame, (new_width, new_height))

    out.write(annotated_frame)

    cv.imshow("YOLOv11 Detection", annotated_frame)

    if cv.waitKey(1) & 0xFF == ord("q"):
        break

    ret, frame = cap.read()

cap.release()
out.release()
cv.destroyAllWindows()