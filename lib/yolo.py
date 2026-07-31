import ultralytics

class Yolo:
    def __init__(self, model_path):
        self.model = ultralytics.YOLO(model_path)
