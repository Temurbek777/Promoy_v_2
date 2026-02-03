import customtkinter as ctk
import tkinter as tk
from icon_utils import make_rounded_image
from PIL import Image, ImageTk
import os

class QRManager:
    def __init__(self, app):
        self.app = app


    def show_qr(self):

        self.qr_click = tk.Label(self.app, bg="white", width=240, height=250)
        self.qr_payme = tk.Label(self.app, bg="white", width=240, height=250)
        self.qr_uzum = tk.Label(self.app, bg="white", width=240, height=250)
        self.qr_click.place(x=5, y=1650)
        self.qr_payme.place(x=425, y=1650)
        self.qr_uzum.place(x=820, y=1650)

        self.click_label = ctk.CTkLabel(self.app, text="Click", font=("Arial", 38, "bold"), text_color="blue", fg_color=self.app.ROOT_COLOR)
        self.payme_label = ctk.CTkLabel(self.app, text="Payme", font=("Arial", 38, "bold"), text_color="cyan", fg_color=self.app.ROOT_COLOR)
        self.uzum_label = ctk.CTkLabel(self.app, text="Uzum", font=("Arial", 38, "bold"), text_color="purple", fg_color=self.app.ROOT_COLOR)

        self.click_label.place(x=80, y=1610)
        self.payme_label.place(x=490, y=1610)
        self.uzum_label.place(x=890, y=1610)

        self.click_qr_files = [
            f for f in os.listdir(self.app.CLICK_QR_FOLDER)
            if f.lower().endswith((".jpg", ".png"))
        ]

        self.payme_qr_files = [
            f for f in os.listdir(self.app.PAYME_QR_FOLDER)
            if f.lower().endswith((".jpg", ".png"))
        ]

        self.uzum_qr_files = [
            f for f in os.listdir(self.app.UZUM_QR_FOLDER)
            if f.lower().endswith((".jpg", ".png"))
        ]


        self.qr_click_path = os.path.join(self.app.CLICK_QR_FOLDER, self.click_qr_files[0])
        self.qr_payme_path = os.path.join(self.app.PAYME_QR_FOLDER, self.payme_qr_files[0])
        self.qr_uzum_path = os.path.join(self.app.UZUM_QR_FOLDER, self.uzum_qr_files[0])

        if self.qr_click_path.lower().endswith((".jpg", ".png")):
            img = Image.open(self.qr_click_path)
            # img = img.rotate(270, expand=True)
            img = img.resize((240, 240), Image.LANCZOS)
            img = make_rounded_image(img, radius=35)  # 👈 MAGIC
            photo = ImageTk.PhotoImage(img)
            self.qr_click.configure(image=photo, bg="black")
            self.qr_click.image = photo
        else:
            print("QR code is not an image")

        if self.qr_payme_path.lower().endswith((".jpg", ".png")):
            img = Image.open(self.qr_payme_path)
            # img = img.rotate(270, expand=True)
            img = img.resize((240, 240), Image.LANCZOS)
            img = make_rounded_image(img, radius=35)  # 👈 MAGIC
            photo = ImageTk.PhotoImage(img)
            self.qr_payme.configure(image=photo, bg="black")
            self.qr_payme.image = photo
        else:
            print("QR code is not an image")

        if self.qr_uzum_path.lower().endswith((".jpg", ".png")):
            img = Image.open(self.qr_uzum_path)
            # img = img.rotate(270, expand=True)
            img = img.resize((240, 240), Image.LANCZOS)
            img = make_rounded_image(img, radius=35)  # 👈 MAGIC
            photo = ImageTk.PhotoImage(img)
            self.qr_uzum.configure(image=photo, bg="black")
            self.qr_uzum.image = photo
        else:
            print("QR code is not an image")
