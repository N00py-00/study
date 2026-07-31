import cv2

class Camera:
    def __init__(self, camera_index=0):
        self.camera = cv2.VideoCapture(camera_index)
        print("Opened:", self.camera.isOpened())

    def read_frame(self):
        ret, frame = self.camera.read()
        if not ret:
            raise RuntimeError("Failed to read frame from camera")
        return frame

    def out_frame(self, frame):
        cv2.imshow("Camera output", frame)
        # 画面を更新
        if cv2.waitKey(1) & 0xFF == ord('q'):
            self.release()
            cv2.destroyAllWindows()
            exit()

    def release(self):
        self.camera.release()