import os
import shutil
import random

# Paths
src_folder = "defectimg"
dest_folder = "dataset"

# Create folders
for split in ["train", "val"]:
    for cls in ["crazing", "pitted_surface", "scratches"]:
        os.makedirs(os.path.join(dest_folder, split, cls), exist_ok=True)

# Split ratio
split_ratio = 0.8

# Move images
for cls in ["crazing", "pitted_surface", "scratches"]:
    images = os.listdir(os.path.join(src_folder, cls, "preprocessed"))
    random.shuffle(images)
    split_idx = int(len(images) * split_ratio)
    train_imgs = images[:split_idx]
    val_imgs = images[split_idx:]

    for img in train_imgs:
        shutil.copy(os.path.join(src_folder, cls, "preprocessed", img),
                    os.path.join(dest_folder, "train", cls, img))
    for img in val_imgs:
        shutil.copy(os.path.join(src_folder, cls, "preprocessed", img),
                    os.path.join(dest_folder, "val", cls, img))