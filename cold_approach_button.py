#!/usr/bin/env python3
"""
Cold Approach Button - floating always-on-top button
Click to open a random TikTok | Drag to move | Right-click to quit
"""

import tkinter as tk
import webbrowser
import random
from pathlib import Path
from PIL import Image, ImageEnhance, ImageTk

TIKTOK_URLS = [
    "https://www.tiktok.com/@thewolfofinsurance/video/7600855553195117854",
    "https://www.tiktok.com/@thewolfofinsurance/video/7592727218107731231",
    "https://www.tiktok.com/@thewolfofinsurance/video/7594540405538999582",
    "https://www.tiktok.com/@thewolfofinsurance/video/7592353627969211679",
    "https://www.tiktok.com/@thewolfofinsurance/video/7591926731045342494",
    "https://www.tiktok.com/@thewolfofinsurance/video/7594930730241641758",
    "https://www.tiktok.com/@thewolfofinsurance/video/7585019321441733919",
    "https://www.tiktok.com/@thewolfofinsurance/video/7586070740189990175",
    "https://www.tiktok.com/@thewolfofinsurance/video/7591938938126863647",
    "https://www.tiktok.com/@thewolfofinsurance/video/7593434686962109726",
    "https://www.tiktok.com/@thewolfofinsurance/video/7611740987878100255",
    "https://www.tiktok.com/@thewolfofinsurance/video/7595293447615941919",
    "https://www.tiktok.com/@thewolfofinsurance/video/7578674364393049374",
    "https://www.tiktok.com/@thewolfofinsurance/video/7593093662813310238",
    "https://www.tiktok.com/@thewolfofinsurance/video/7593471220444712223",
    "https://www.tiktok.com/@thewolfofinsurance/video/7588944991645404446",
    "https://www.tiktok.com/@thewolfofinsurance/video/7595297172283804959",
    "https://www.tiktok.com/@thewolfofinsurance/video/7595701235550817567",
]

IMAGE_PATH = Path(__file__).parent / "button_image.jpg"
SIZE       = 120   # px
START_X    = 100   # offset from right edge
START_Y    = 180   # offset from top


class FloatingButton:
    def __init__(self):
        self.root     = tk.Tk()
        self._drag_x  = 0
        self._drag_y  = 0
        self._dragged = False

        self._setup_window()
        self._build_ui()
        self._bind_events()
        self.root.mainloop()

    def _setup_window(self):
        r = self.root
        r.title("")
        r.overrideredirect(True)
        r.wm_attributes("-topmost", True)
        r.resizable(False, False)

        sw = r.winfo_screenwidth()
        x  = sw - SIZE - START_X
        r.geometry(f"{SIZE}x{SIZE}+{x}+{START_Y}")

    def _build_ui(self):
        if IMAGE_PATH.exists():
            img = Image.open(IMAGE_PATH).convert("RGB")
            w, h = img.size
            s = min(w, h)
            img = img.crop(((w-s)//2, (h-s)//2, (w+s)//2, (h+s)//2))
            img = img.resize((SIZE, SIZE), Image.LANCZOS)

            # Normal photo
            self._photo_normal = ImageTk.PhotoImage(img)

            # Pressed: slightly smaller + darker, centered on black background
            pressed_size = int(SIZE * 0.88)
            small = img.resize((pressed_size, pressed_size), Image.LANCZOS)
            small = ImageEnhance.Brightness(small).enhance(0.65)
            canvas = Image.new("RGB", (SIZE, SIZE), (0, 0, 0))
            offset = (SIZE - pressed_size) // 2
            canvas.paste(small, (offset, offset))
            self._photo_pressed = ImageTk.PhotoImage(canvas)

            self._label = tk.Label(self.root, image=self._photo_normal,
                                   cursor="hand2", borderwidth=0)
        else:
            self._photo_normal  = None
            self._photo_pressed = None
            self._label = tk.Label(
                self.root, text="🔥 Cold\nApproach",
                font=("Helvetica Neue", 13, "bold"),
                bg="#FF0050", fg="white",
                cursor="hand2", borderwidth=0,
            )

        self._label.place(relx=0, rely=0, relwidth=1, relheight=1)

    def _bind_events(self):
        for w in (self.root, self._label):
            w.bind("<ButtonPress-1>",   self._on_press)
            w.bind("<B1-Motion>",       self._on_drag)
            w.bind("<ButtonRelease-1>", self._on_release)
            w.bind("<Button-2>",        self._show_menu)
            w.bind("<Button-3>",        self._show_menu)

        self._menu = tk.Menu(self.root, tearoff=0)
        self._menu.add_command(label="Open TikTok", command=self._open_tiktok)
        self._menu.add_separator()
        self._menu.add_command(label="Quit", command=self.root.destroy)

    def _on_press(self, event):
        self._drag_x  = event.x_root - self.root.winfo_x()
        self._drag_y  = event.y_root - self.root.winfo_y()
        self._dragged = False
        if self._photo_pressed:
            self._label.config(image=self._photo_pressed)
        else:
            self._label.config(bg="#CC003F")

    def _on_drag(self, event):
        self.root.geometry(f"+{event.x_root - self._drag_x}"
                           f"+{event.y_root - self._drag_y}")
        self._dragged = True

    def _on_release(self, event):
        if self._photo_normal:
            self._label.config(image=self._photo_normal)
        else:
            self._label.config(bg="#FF0050")
        if not self._dragged:
            self.root.after(80, self._open_tiktok)
        return "break"

    def _open_tiktok(self):
        webbrowser.open(random.choice(TIKTOK_URLS))

    def _show_menu(self, event):
        try:
            self._menu.tk_popup(event.x_root, event.y_root)
        finally:
            self._menu.grab_release()


if __name__ == "__main__":
    FloatingButton()
