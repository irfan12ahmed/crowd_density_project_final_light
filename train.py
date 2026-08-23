# train.py
from ultralytics import YOLO

# Load a YOLOv8 model (pretrained)
model = YOLO("yolov8n.pt")  # or yolov8s.pt for bigger model

# Train the model using your dataset
# data.yaml should be in the same folder or give full path
model.train(
    data="data.yaml",   # path to your dataset yaml
    epochs=50,
    imgsz=640,
    project="runs/train",  # where outputs are saved
    name="exp1",           # folder name inside runs/train
    verbose=True
)