import customtkinter as ctk
from PIL import Image, ImageTk, ImageDraw
from path_utils import asset


#----------------- Add icon -----------------------------------------------
def add_icon(parent, icon, anchor="n", relx=0.9, rely=0.1):
    label = ctk.CTkLabel(
        parent,
        image=icon,
        text="",  # no text
        fg_color=parent.cget("fg_color")
    )
    label.place(
        relx=relx, rely=rely, anchor=anchor  # adjust y position if needed
    )
#===============

def load_icon(path, angle=0, width=60, height=60):
    img = Image.open(asset(path)).resize((width, height))
    img = img.rotate(angle, expand=True)
    return ImageTk.PhotoImage(img)

def make_rounded_image(img, radius=30):
    img = img.convert("RGBA")
    w, h = img.size

    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, w, h), radius=radius, fill=255)

    img.putalpha(mask)
    return img