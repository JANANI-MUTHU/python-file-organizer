import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Word Files": [".doc", ".docx"],
    "PDFs": [".pdf"],
    "PPT Files": [".ppt", ".pptx"],
    "Excel Files": [".xls", ".xlsx"],
    "ZIP Files": [".zip", ".rar"]
}

selected_folder = ""

def select_folder():
    global selected_folder
    selected_folder = filedialog.askdirectory()
    if selected_folder:
        folder_label.config(text=f"Selected Folder:\n{selected_folder}")

def organize_files():
    if not selected_folder:
        messagebox.showwarning("Warning", "Please select a folder first!")
        return

    for folder in FILE_TYPES:
        folder_path = os.path.join(selected_folder, folder)
        if not os.path.exists(folder_path):
            os.mkdir(folder_path)

    for item in os.listdir(selected_folder):
        item_path = os.path.join(selected_folder, item)

        if os.path.isdir(item_path):
            continue

        _, ext = os.path.splitext(item)

        for folder, extensions in FILE_TYPES.items():
            if ext.lower() in extensions:
                shutil.move(item_path, os.path.join(selected_folder, folder, item))
                break

    messagebox.showinfo("Success", "Files organized successfully!")

# UI Window
root = tk.Tk()
root.title("Python File Organizer")
root.geometry("400x300")

tk.Label(root, text="File Organizer", font=("Arial", 16, "bold")).pack(pady=10)

tk.Button(root, text="Select Folder", command=select_folder, width=20).pack(pady=10)

folder_label = tk.Label(root, text="No folder selected", wraplength=350)
folder_label.pack(pady=5)

tk.Button(root, text="Organize Files", command=organize_files, width=20).pack(pady=20)

root.mainloop()
