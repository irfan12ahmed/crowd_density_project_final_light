from ultralytics import YOLO
import os

# ==== CONFIG ====
model_path = "runs/train/exp15/weights/best.pt"
img_folder = "dataset/test/images"
label_folder = "dataset/test/labels"

# Threshold values to test
thresholds = [5, 10, 15, 20, 25, 30]

# Load model
model = YOLO(model_path)

print("🔍 Tuning crowd threshold...\n")

best_acc = 0
best_t = 0

for t in thresholds:
    correct = 0
    total = 0

    for img_name in os.listdir(img_folder):
        if not img_name.lower().endswith((".jpg", ".png", ".jpeg")):
            continue

        label_path = os.path.join(label_folder, os.path.splitext(img_name)[0] + ".txt")
        if not os.path.exists(label_path):
            continue

        # True people count (from labels)
        with open(label_path, "r") as f:
            true_count = len(f.readlines())

        # Predicted people count (from YOLO)
        results = model(os.path.join(img_folder, img_name), verbose=False)
        pred_count = sum(
            1 for r in results for box in r.boxes if model.names[int(box.cls[0])] == "people"
        )

        # Determine crowded or not for true and predicted
        true_label = "crowded" if true_count > t else "not"
        pred_label = "crowded" if pred_count > t else "not"

        if true_label == pred_label:
            correct += 1
        total += 1

    acc = correct / total if total > 0 else 0
    print(f"Threshold={t:2d}: Accuracy={acc*100:.2f}%")

    if acc > best_acc:
        best_acc = acc
        best_t = t

print(f"\n✅ Best threshold: {best_t} with accuracy {best_acc*100:.2f}%")