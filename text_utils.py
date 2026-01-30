import tkinter as tk
from PIL import Image, ImageDraw

def add_rotated_text(parent, text, size=26, color="white"):
    canvas = tk.Canvas(
        parent,
        bg=parent.cget("fg_color"),
        highlightthickness=0
    )
    canvas.place(relwidth=1, relheight=1)

    canvas.create_text(
        parent.winfo_reqwidth() // 2,
        parent.winfo_reqheight() // 2,
        text=text.upper(),
        fill=color,
        font=("Arial", size, "bold"),
        angle=270
    )

def add_rotated_text2(parent, text, size=26, color="white", x=0, y=0, width=100, height=100):
    canvas = tk.Canvas(
        parent,
        bg=parent.cget("fg_color"),
        highlightthickness=0
    )
    canvas.place(x=x, y=y)

    canvas.create_text(
        width,
        height,
        text=text.upper(),
        fill=color,
        font=("Arial", size, "bold"),
        angle=270
    )

def make_rounded_image(img, radius=30):
    img = img.convert("RGBA")
    w, h = img.size

    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, w, h), radius=radius, fill=255)

    img.putalpha(mask)
    return img