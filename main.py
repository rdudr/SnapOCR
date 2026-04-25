import tkinter as tk
import tkinter.messagebox
import keyboard
import mss
import mss.tools
from PIL import Image, ImageTk, ImageEnhance
import pytesseract
import pyperclip
import json
import os
import sys

# Try to set tesseract cmd if it's bundled next to the exe or installed globally
bundled_tesseract = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), "Tesseract-OCR", "tesseract.exe")
if os.path.exists(bundled_tesseract):
    pytesseract.pytesseract.tesseract_cmd = bundled_tesseract
elif os.path.exists(r"C:\Program Files\Tesseract-OCR\tesseract.exe"):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
elif os.path.exists(r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

class SnippingTool:
    def __init__(self):
        self.root = None
        self.start_x = None
        self.start_y = None
        self.rect_id = None
        self.highlight_id = None
        self.canvas = None
        self.original_img = None
        self.monitor = None

    def start_snip(self):
        # 1. Freeze screen by capturing the whole virtual desktop
        with mss.mss() as sct:
            self.monitor = sct.monitors[0]  # All monitors combined
            sct_img = sct.grab(self.monitor)
            self.original_img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

        # 2. Dim the screenshot
        enhancer = ImageEnhance.Brightness(self.original_img)
        self.dimmed_img = enhancer.enhance(0.4)

        # 3. Create full-screen borderless Tkinter window
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        # Position the window across the entire virtual desktop
        self.root.geometry(f"{self.monitor['width']}x{self.monitor['height']}+{self.monitor['left']}+{self.monitor['top']}")
        self.root.attributes('-topmost', True)
        self.root.config(cursor="cross")

        self.tk_dimmed_img = ImageTk.PhotoImage(self.dimmed_img)

        self.canvas = tk.Canvas(self.root, cursor="cross", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.tk_dimmed_img, anchor="nw")

        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)
        
        # Press Escape to cancel
        self.root.bind("<Escape>", lambda e: self.root.destroy())

        # Force focus so escape key works immediately
        self.root.focus_force()

        self.root.mainloop()

    def on_button_press(self, event):
        self.start_x = self.canvas.canvasx(event.x)
        self.start_y = self.canvas.canvasy(event.y)

    def on_move_press(self, event):
        cur_x = self.canvas.canvasx(event.x)
        cur_y = self.canvas.canvasy(event.y)
        
        x1, y1 = min(self.start_x, cur_x), min(self.start_y, cur_y)
        x2, y2 = max(self.start_x, cur_x), max(self.start_y, cur_y)

        # Remove previous highlights
        if self.rect_id:
            self.canvas.delete(self.rect_id)
        if self.highlight_id:
            self.canvas.delete(self.highlight_id)

        if x2 - x1 > 0 and y2 - y1 > 0:
            # Crop the original bright image and display it over the dimmed one
            cropped = self.original_img.crop((x1, y1, x2, y2))
            self.tk_cropped_img = ImageTk.PhotoImage(cropped)
            self.highlight_id = self.canvas.create_image(x1, y1, image=self.tk_cropped_img, anchor="nw")
            # Draw a red border around it
            self.rect_id = self.canvas.create_rectangle(x1, y1, x2, y2, outline='red', width=2)

    def on_button_release(self, event):
        end_x = self.canvas.canvasx(event.x)
        end_y = self.canvas.canvasy(event.y)
        x1 = min(self.start_x, end_x)
        y1 = min(self.start_y, end_y)
        x2 = max(self.start_x, end_x)
        y2 = max(self.start_y, end_y)
        
        self.root.destroy()
        
        # Don't capture if area is too small
        if x2 - x1 < 10 or y2 - y1 < 10:
            return

        cropped = self.original_img.crop((int(x1), int(y1), int(x2), int(y2)))
        self.process_snip(cropped)

    def process_snip(self, img):
        try:
            # Perform OCR
            text = pytesseract.image_to_string(img)
            if text.strip():
                pyperclip.copy(text.strip())
                print("Text copied to clipboard!")
            else:
                print("No text found.")
        except pytesseract.pytesseract.TesseractNotFoundError:
            self.show_error("Tesseract Missing", "Tesseract OCR is not installed or not found!\n\nPlease install Tesseract from:\nhttps://github.com/UB-Mannheim/tesseract/wiki\n\nInstall it to the default path (C:\\Program Files\\Tesseract-OCR).")
        except Exception as e:
            self.show_error("OCR Error", f"An error occurred during OCR:\n\n{e}")

    def show_error(self, title, message):
        hidden_root = tk.Tk()
        hidden_root.withdraw()
        tkinter.messagebox.showerror(f"SnapOCR - {title}", message)
        hidden_root.destroy()

def trigger_snip():
    print("Hotkey pressed! Starting snip...")
    tool = SnippingTool()
    tool.start_snip()

def main():
    config_path = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), "config.json")
    hotkey = 'alt+shift+t'
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
                hotkey = config.get("hotkey", hotkey)
        except Exception as e:
            print(f"Error loading config.json: {e}")

    print("SnapOCR is running in the background.")
    print(f"Press {hotkey.upper()} to take a snippet.")
    
    keyboard.add_hotkey(hotkey, trigger_snip)
    
    keyboard.wait()

if __name__ == "__main__":
    main()
