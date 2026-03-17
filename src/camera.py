import cv2
import threading
import time

class Camera:
    def __init__(self, source=0):
        self.video = cv2.VideoCapture(source)
        (self.grabbed, self.frame) = self.video.read()
        self.read_lock = threading.Lock()
        self.running = True
        # Use daemon thread so it doesn't block exit
        self.thread = threading.Thread(target=self.update, args=(), daemon=True)
        self.thread.start()

    def update(self):
        while self.running:
            (grabbed, frame) = self.video.read()
            if grabbed:
                with self.read_lock:
                    self.grabbed = grabbed
                    self.frame = frame
            else:
                # If we lose the camera, wait a bit before retrying
                time.sleep(0.1)

    def get_frame(self):
        with self.read_lock:
            if not self.grabbed:
                return None
            # Encode frame to jpeg
            ret, jpeg = cv2.imencode('.jpg', self.frame)
            return jpeg.tobytes()

    def stop(self):
        self.running = False
        if self.thread.is_alive():
            self.thread.join(timeout=1.0)
        self.video.release()

def gen_frames(camera):
    # Check camera.running to allow the generator (and the stream) to terminate
    while camera.running:
        frame = camera.get_frame()
        if frame is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        # Tiny sleep to prevent CPU spiking in the generator loop
        time.sleep(0.01)
