import os
import time
import tkinter as tk
from PIL import Image, ImageTk
import customtkinter as ctk
from video import play_video_vlc

class AdsManager:
    def __init__(self, app):
        self.app = app
        self.ads_visible = False
        self.current_ad = 0
        self.current_right_ad = 0
        self.current_bottom_ad = 0

    # ---------------- IDLE CHECK ----------------
    def check_idle(self):
        if not self.ads_visible:
            if time.time() - self.app.last_activity_time > self.app.IDLE_TIME_SECONDS:
                self.show_ads()
        self.app.after(1000, self.check_idle)

    # ---------------- MAIN ADS ------------------
    def show_ads(self):
        self.ads_visible = True

        self.ads_frame = ctk.CTkFrame(self.app, fg_color="black")
        self.ads_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.ad_label = tk.Label(self.ads_frame, bg="black")
        self.ad_label.pack(fill="both", expand=True)

        self.ads_files = [
            f for f in os.listdir(self.app.ADS_FOLDER)
            if f.lower().endswith((".jpg", ".png", ".mp4"))
        ]

        self.play_ad()

    def hide_ads(self):
        self.ads_visible = False

        if hasattr(self, "vlc_player"):
            self.vlc_player.stop()
            self.vlc_player.release()

        if hasattr(self, "ads_frame"):
            self.ads_frame.destroy()

    def play_ad(self):
        if not self.ads_visible:
            return

        path = os.path.join(self.app.ADS_FOLDER, self.ads_files[self.current_ad])

        if path.lower().endswith((".jpg", ".png")):
            img = Image.open(path)
            img = img.rotate(270, expand=True)
            img = img.resize((1500, 1080), Image.LANCZOS)


            photo = ImageTk.PhotoImage(img)
            self.ad_label.config(image=photo)
            self.ad_label.image = photo
            self.app.after(5000, self.next_ad)
        else:
            self.vlc_player = play_video_vlc(self.ad_label, path)

    def next_ad(self):
        self.current_ad = (self.current_ad + 1) % len(self.ads_files)
        self.play_ad()

    # ---------------- RIGHT ADS -----------------
    def show_right_ads(self):
        self.right_frame = ctk.CTkFrame(self.app, fg_color="black", width=600, height=450)
        self.right_frame.place(x=450, y=600)

        self.right_label = tk.Label(self.right_frame, bg="black")
        self.right_label.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.right_files = [
            f for f in os.listdir(self.app.RIGHT_ADS_FOLDER)
            if f.lower().endswith((".jpg", ".png", ".mp4"))
        ]

        self.play_right_ad()

    def play_right_ad(self):
        path = os.path.join(self.app.RIGHT_ADS_FOLDER, self.right_files[self.current_right_ad])

        if path.lower().endswith((".jpg", ".png")):
            img = Image.open(path).resize((500, 700))
            img = img.rotate(270, expand=True)
            photo = ImageTk.PhotoImage(img)
            self.right_label.config(image=photo)
            self.right_label.image = photo
            self.app.after(5000, self.next_right_ad)
        else:
            self.vlc_right_player = play_video_vlc(self.right_label, path)

    def next_right_ad(self):
        self.current_right_ad = (self.current_right_ad + 1) % len(self.right_files)
        self.play_right_ad()


    # def show_bottom_ad(self):
    #     self.bottom_frame = ctk.CTkFrame(self.app, fg_color="red", width=250, height=1080)
    #     self.bottom_frame.place(x=0, y=0)
    #
    #     self.bottom_label = tk.Label(self.bottom_frame, bg="red")
    #     self.bottom_label.place(relx=0, rely=0, relwidth=1, relheight=1)
    #
    #     self.bottom_files = [
    #         f for f in os.listdir(self.app.BOTTOM_ADS_FOLDER)
    #         if f.lower().endswith((".jpg", ".png", ".mp4"))
    #     ]
    #
    #     self.play_bottom_ad()
    #
    # def play_bottom_ad(self):
    #     path = os.path.join(self.app.BOTTOM_ADS_FOLDER, self.bottom_files[self.current_bottom_ad])
    #
    #     if path.lower().endswith((".jpg", ".png")):
    #         img = Image.open(path).resize((1080, 250))
    #         img = img.rotate(270, expand=True)
    #         photo = ImageTk.PhotoImage(img)
    #         self.bottom_label.config(image=photo)
    #         self.bottom_label.image = photo
    #         self.app.after(5000, self.next_bottom_ad)
    #     else:
    #         self.vlc_bottom_player = play_video_vlc(self.bottom_label, path, scaling=0.5)
    #
    # def next_bottom_ad(self):
    #     self.current_bottom_ad = (self.current_bottom_ad + 1) % len(self.bottom_files)
    #     self.play_bottom_ad()