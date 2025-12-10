# ...existing code...
import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk

class BrightnessContrastApp:
    def __init__(self, master):
        self.master = master
        master.title("Brightness & Contrast Adjuster")

        self.orig_image = None
        self.work_image = None
        self.photo = None
        self.max_display_size = (800, 600)

        # UI: buttons
        btn_frame = tk.Frame(master)
        btn_frame.pack(padx=8, pady=6, anchor="w")

        tk.Button(btn_frame, text="Open Image", command=self.open_image).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Save As...", command=self.save_image).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Reset", command=self.reset).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Quit", command=master.quit).pack(side="left", padx=4)

        # Sliders
        sliders_frame = tk.Frame(master)
        sliders_frame.pack(fill="x", padx=8)

        tk.Label(sliders_frame, text="Brightness").grid(row=0, column=0, sticky="w")
        self.b_slider = tk.Scale(sliders_frame, from_=0.1, to=2.0, resolution=0.01,
                                 orient="horizontal", length=360, command=self.update_preview)
        self.b_slider.set(1.0)
        self.b_slider.grid(row=0, column=1, padx=6, pady=4)

        tk.Label(sliders_frame, text="Contrast").grid(row=1, column=0, sticky="w")
        self.c_slider = tk.Scale(sliders_frame, from_=0.1, to=10.0, resolution=0.01,
                                 orient="horizontal", length=360, command=self.update_preview)
        self.c_slider.set(1.0)
        self.c_slider.grid(row=1, column=1, padx=6, pady=4)

        
        self.canvas = tk.Label(master, bg="#f0f0f0")
        self.canvas.pack(padx=8, pady=8)

        self.canvas.config(text="Open an image to begin", bg="#f0f0f0", compound="center")

    def open_image(self):

        path = filedialog.askopenfilename(
            title="Open image",
            filetypes=[
                ("Image files", ("*.png", "*.jpg", "*.jpeg", "*.bmp", "*.tif", "*.tiff"))
            ]
        )
        if not path:
            return
        
        bgr = cv2.imread(path, cv2.IMREAD_COLOR)
        if bgr is None:
            messagebox.showerror("Open error", f"Could not open image: {path}")
            return
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        self.orig_image = rgb  
        self.reset_sliders()
        self.update_preview()

    def reset_sliders(self):
        self.b_slider.set(1.0)
        self.c_slider.set(1.0)

    def reset(self):
        if self.orig_image:
            self.reset_sliders()
            self.update_preview()

    def apply_adjustments(self, img):
        
        if img is None:
            return None
        arr = img.astype(np.float32)
    
        # Apply gamma 
        gamma = float(self.b_slider.get())
        if gamma <= 0:
            gamma = 1.0
        arr = 255.0 * np.power(arr / 255.0, gamma)
        arr = np.clip(arr, 0, 255).astype(np.uint8)


        # Contrast: CLAHE 
        c_val = float(self.c_slider.get())  
        
        clahe = cv2.createCLAHE(c_val, (5, 5))

        clahe_img_rgb = cv2.merge([clahe.apply(arr[:,:,i]) for i in range(3)])
        return clahe_img_rgb


    def update_preview(self, _=None):
        if self.orig_image is None:
            return

        # apply adjustments (orig_image is a numpy RGB array)
        arr = self.apply_adjustments(self.orig_image)
        if arr is None:
            return
        self.work_image = arr

        # fit image to max_display_size preserving aspect ratio (no upscaling)
        h, w = arr.shape[:2]
        maxw, maxh = self.max_display_size
        if w == 0 or h == 0:
            disp_arr = arr
        else:
            scale = min(maxw / w, maxh / h)
            scale = min(scale, 1.0)
            if scale < 1.0:
                new_w = max(1, int(w * scale))
                new_h = max(1, int(h * scale))
                disp_arr = cv2.resize(arr, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
            else:
                disp_arr = arr

        # convert to PIL Image for ImageTk
        disp_img = Image.fromarray(disp_arr)
        self.photo = ImageTk.PhotoImage(disp_img)
        # update label and set its pixel size to image size so full image displays
        self.canvas.config(image=self.photo, text="", bg="#f0f0f0", compound="center", width=disp_img.width, height=disp_img.height)
        self.canvas.image = self.photo
    # ...existing code...
    def save_image(self):
        if self.work_image is None:
            messagebox.showinfo("No image", "Open and adjust an image first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All files", "*.*")])
        if not path:
            return
        try:
            # save current working image (self.work_image is numpy RGB) using OpenCV
            to_save = cv2.cvtColor(self.work_image, cv2.COLOR_RGB2BGR)
            cv2.imwrite(path, to_save)
            messagebox.showinfo("Saved", f"Image saved to:\n{path}")
        except Exception as e:
            messagebox.showerror("Save error", f"Could not save image:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BrightnessContrastApp(root)
    root.mainloop()
# ...existing code...