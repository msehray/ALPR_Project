import os
import shutil
import random
from pathlib import Path

# PATHS — Already updated for your system
images_dir = Path(r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_raw\images")
labels_all = Path(r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_yolo\labels_all")

out_images = Path(r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_yolo\images")
out_labels = Path(r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_yolo\labels")

# Make sure train/val/test folders exist
for folder in [
    out_images/"train", out_images/"val", out_images/"test",
    out_labels/"train", out_labels/"val", out_labels/"test"
]:
    folder.mkdir(parents=True, exist_ok=True)

# Step 1: get all valid image files
all_images = [f for f in images_dir.iterdir() if f.suffix.lower() in [".jpg",".png",".jpeg"]]
all_images = [f for f in all_images if (labels_all / (f.stem + ".txt")).exists()]

print(f"Found {len(all_images)} images with labels.")

# Shuffle the dataset
random.shuffle(all_images)

# 70/20/10 split
n = len(all_images)
n_train = int(0.7 * n)
n_val = int(0.2 * n)

train_files = all_images[:n_train]
val_files = all_images[n_train:n_train+n_val]
test_files = all_images[n_train+n_val:]

def copy_data(file_list, subset):
    for img_path in file_list:
        img_name = img_path.name
        label_path = labels_all / f"{img_path.stem}.txt"

        # Copy image
        shutil.copy(img_path, out_images/subset/img_name)
        # Copy label
        shutil.copy(label_path, out_labels/subset/f"{img_path.stem}.txt")

# Copy to respective folders
copy_data(train_files, "train")
copy_data(val_files, "val")
copy_data(test_files, "test")

print("Dataset split completed!")
print(f"Train: {len(train_files)}")
print(f"Val:   {len(val_files)}")
print(f"Test:  {len(test_files)}")
