import time
import cv2
from camera import Camera


def run_test(source=0, iterations=120, main_sleep=0.05):
    cam = Camera(source=source)
    cam.start()

    if not cam.source.isOpened():
        print(f"Could not open video source: {source}")
        return

    # Wait briefly for the first frame so timestamps start cleanly
    deadline = time.monotonic() + 3.0
    while cam.get_lframe() is None and time.monotonic() < deadline:
        time.sleep(0.01)

    last_frame_id = None
    start_time = time.monotonic()

    try:
        for i in range(iterations):
            loop_start = time.monotonic()
            frame = cam.get_lframe()

            if frame is not None:
                # id(frame) changes whenever _loop assigns a new captured frame object
                frame_id = id(frame)
                is_new = frame_id != last_frame_id
                last_frame_id = frame_id

                elapsed = time.monotonic() - start_time
                wall_ts = time.strftime("%H:%M:%S") + f".{int((time.time() % 1) * 1000):03d}"
                print(
                    f"iter={i:03d} | wall={wall_ts} | elapsed={elapsed:6.3f}s | "
                    f"new_frame={str(is_new):5s} | shape={frame.shape}"
                )

                cv2.imshow("Live Camera Test", frame)

            # cv2.waitKey(1) pumps the OpenCV GUI event loop so the window stays responsive
            if cv2.waitKey(1) & 0xFF == ord("q"):
                print("Stopped early via 'q'.")
                break

            # Simulate slow main-thread work
            remaining = main_sleep - (time.monotonic() - loop_start)
            if remaining > 0:
                time.sleep(remaining)
    finally:
        cam.stop()


if __name__ == "__main__":
    run_test(source=0, iterations=120, main_sleep=0.05)