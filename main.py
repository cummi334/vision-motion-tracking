import cv2
import time
from datetime import datetime
from pathlib import Path

#cv2.VideoCapture(0)           # Default webcam
#cv2.VideoCapture(1)           # Another camera
#cv2.VideoCapture("video.mp4") # Recorded video



cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Could not open camera")

previous_time = time.perf_counter()

grayscale = False
mirror = True
screenshot_dir = Path(__file__).resolve().parent / "results"

fps = None
alpha = 0.1

try:
    while True:
        
        ret, frame = cap.read()

        if not ret:
            print("Failed to capture frame")
            break

        current_time = time.perf_counter()
        elapsed = current_time - previous_time
        previous_time = current_time

        instant_fps = 1.0 / elapsed if elapsed > 0 else 0.0

        if fps is None:
            fps = instant_fps
        else:
            fps = alpha * instant_fps + (1 - alpha) * fps

        if mirror:
            frame = cv2.flip(frame, 1)

        if grayscale:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            255 if grayscale else (0, 255, 0),
            2
        )

        cv2.imshow("Live Camera", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("g"):
            grayscale = not grayscale
        elif key == ord("m"):
            mirror = not mirror
        elif key == ord("s"):
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            screenshot_path = screenshot_dir / f"screenshot_{timestamp}.png"
            if cv2.imwrite(str(screenshot_path), frame):
                print(f"Screenshot saved: {screenshot_path}")
            else:
                print(f"Failed to save screenshot: {screenshot_path}")


finally:
    cap.release()
    cv2.destroyAllWindows()
