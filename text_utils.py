import tkinter as tk

#-------------------- Add rotated text -----------------------------------
def add_rotated_text(parent, text, color="white", size=26, x=20, y=20, width=40, height=80):
    canvas = tk.Canvas(
        parent,
        bg=parent.cget("fg_color"),
        highlightthickness=0
    )
    canvas.place(
                    x=x,
                    y=y,
                    width=parent.cget("width") - x * 2,
                    height=parent.cget("height") - y * 2
    )

    canvas.create_text(
        (parent.cget("width") - x * 2) // 2,
        (parent.cget("height") - y * 2) // 2,
        text=text.upper(),
        fill=color,
        font=("Arial", size, "bold"),
        angle=0  # <<< THIS IS THE KEY
    )
