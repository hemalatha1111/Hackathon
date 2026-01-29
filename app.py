import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from ultralytics import YOLO

print("Loading model...")

# CHANGE this path to your actual best.pt path
model = YOLO(r"C:\Users\HP\Desktop\Project\runs\classify\train2\weights\best.pt")


print("Model loaded successfully!")

def open_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
    if not file_path:
        return

    results = model.predict(file_path)
    pred_class = results[0].names[results[0].probs.top1]

    img = Image.open(file_path)
    img = img.resize((300, 300))
    photo = ImageTk.PhotoImage(img)

    image_label.config(image=photo)
    image_label.image = photo

    result_label.config(text=f"Defect Type: {pred_class}")

root = tk.Tk()
root.title("Defect Detection App")
root.geometry("400x450")

btn = tk.Button(root, text="Upload Image", command=open_image)
btn.pack(pady=10)

image_label = tk.Label(root)
image_label.pack()

result_label = tk.Label(root, text="Defect Type: ", font=("Arial", 14))
result_label.pack(pady=10)

root.mainloop()