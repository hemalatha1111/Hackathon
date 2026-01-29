from ultralytics import YOLO

model = YOLO("yolov8n-cls.pt")

# Give dataset folder path, not yaml file
model.train(data="dataset", epochs=10)