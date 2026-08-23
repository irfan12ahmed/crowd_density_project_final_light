from ultralytics import YOLO
import os

# Load trained model
model = YOLO(r"C:\Users\ASUS\Downloads\crowd_project\runs\train\exp15\weights\best.pt")

# Path to test images and labels
img_folder = "dataset/test/images"
label_folder = "dataset/test/labels"

# Evaluation loop
total_abs_error = 0
total_images = 0

for img_name in os.listdir(img_folder):
    if not img_name.lower().endswith((".jpg", ".png", ".jpeg")):
        continue

    img_path = os.path.join(img_folder, img_name)
    label_path = os.path.join(label_folder, os.path.splitext(img_name)[0] + ".txt")

    # Get true count
    with open(label_path, "r") as f:
        lines = f.readlines()
    true_count = len(lines)

    # Run YOLO detection
    results = model(img_path, verbose=False)
    pred_count = 0
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if model.names[cls] == "people":
                pred_count += 1

    abs_error = abs(true_count - pred_count)
    total_abs_error += abs_error
    total_images += 1

    print(f"{img_name}: True={true_count}, Pred={pred_count}, Error={abs_error}")

# Mean Absolute Error (MAE)
mae = total_abs_error / total_images
print(f"\n✅ Mean Absolute Error (MAE): {mae:.2f}")