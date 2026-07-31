import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.camera import Camera
# from lib.yolo import Yolo

class Main:
    def __init__(self):
        self.camera = Camera()
        self.yolo = Yolo(r"C:\Users\yuu07\vscode\Python\3rdparty\Yolo_Model\yolo11n-pose.pt")

    def run(self):
        while True:
            frame = self.camera.read_frame()
            results = self.yolo.model(frame)
            self.camera.out_frame(results[0].plot())

if __name__ == "__main__":
    main = Main()
    main.run()