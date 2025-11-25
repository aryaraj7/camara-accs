"""Graphical interface using tkinter with YES/NO buttons.

Click YES: capture an image and save it
Click NO: ask to close / show cancel message
"""

import tkinter as tk
from tkinter import messagebox
from .camera import capture_image
from .storage import save_image


def run_app():
    root = tk.Tk()
    root.title("Webcam Capture")
    root.geometry("320x160")

    label = tk.Label(root, text="Take a photo using your webcam?", font=(None, 12))
    label.pack(pady=(10, 5))

    # frame for buttons
    buttons = tk.Frame(root)
    buttons.pack(pady=5)

    def on_yes():
        # Capture immediately (buttons disabled to avoid double-clicks)
        yes_btn.config(state=tk.DISABLED)
        no_btn.config(state=tk.DISABLED)

        messagebox.showinfo("Info", "Opening webcam to capture image...")
        frame = capture_image()
        if frame is None:
            messagebox.showerror("Error", "Unable to capture an image from the webcam.")
            yes_btn.config(state=tk.NORMAL)
            no_btn.config(state=tk.NORMAL)
            return

        try:
            path = save_image(frame)
            messagebox.showinfo("Saved", f"Image saved to:\n{path}")
        except Exception as exc:
            messagebox.showerror("Error", f"Failed to save image: {exc}")

        yes_btn.config(state=tk.NORMAL)
        no_btn.config(state=tk.NORMAL)

    def on_no():
        # Ask to close or show cancel
        if messagebox.askyesno("Cancel", "Cancel and close the app?"):
            root.destroy()
        else:
            messagebox.showinfo("Cancelled", "Action was cancelled.")

    yes_btn = tk.Button(buttons, text="YES", width=12, bg="#2ecc71", fg="white", command=on_yes)
    no_btn = tk.Button(buttons, text="NO", width=12, bg="#e74c3c", fg="white", command=on_no)
    yes_btn.grid(row=0, column=0, padx=12)
    no_btn.grid(row=0, column=1, padx=12)

    root.mainloop()
