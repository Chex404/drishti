import torch

class ObjectDetector:
    def __init__(self, confidence=0.5):
        self.model = torch.hub.load(
            "ultralytics/yolov5",
            "yolov5s",
            trust_repo=True
        )
        self.model.conf = confidence

    def detect(self, frame):
        results = self.model(frame, size=640)
        detections = []

        for *xyxy, conf, cls in results.xyxy[0]:
            x1, y1, x2, y2 = map(int, xyxy)
            label = self.model.names[int(cls)]

            detections.append({
                "bbox": (x1, y1, x2, y2),
                "label": label,
                "confidence": float(conf)
            })

        return detections
