"""
    Bu modul ekranga Reklama chiqarish uchun ishlatiladi.
    Ekranning 2ta joyiga reklama qo'ysa bo'ladi: Ekranni o'ziga agar 20 sekund mobaynida
    hech qanday harakat bo'lmasa reklama chiqadi (play_ad). Ikkinchi ekranni o'ng tarafiga bo'sh
    joyiga reklama qo'ysa bo'ladi (play_right_ad).
    Ikki xil reklama qo'ysa bo'ladi: rasm va video

"""

import os
import time
import tkinter as tk
from PIL import Image, ImageTk
import customtkinter as ctk
from video import play_video_vlc

class AdsManager:
    """
    Bu reklama menejeri main.py kodida ishlatilgan
    """

    def __init__(self, app):
        self.app = app
        self.ads_visible = False
        self.current_ad = 0
        self.current_right_ad = 0
        self.current_bottom_ad = 0

    # ---------------- IDLE CHECK ----------------
    def check_idle(self):
        """
        Bu funksiya har sekundda ekranda harakat bo'lganini kuzatib turadi
        Agar (IDLE_TIME_SECONDS) sekund harakat kuzatilmasa show_ads() funksiyasini chaqirdai,
        yani ekranda reklama ko'rsatadi
        """
        if not self.ads_visible:
            if time.time() - self.app.last_activity_time > self.app.IDLE_TIME_SECONDS:
                self.show_ads()
        self.app.after(1000, self.check_idle)
#=================


#----------------- MAIN ADS ------------------------
    def show_ads(self):
        """
         Bu funksiya Ekranga reklama qo'yish uchun frame va label yaratadi
         va ADS_FOLDERdan reklama uchun yuklangan fayllarni ads_files listiga joylidi
         Bu funksiya (check_idle) funksiyasi ichida chaqiriladi
        """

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
#==================


#------------------- HIDE ADS -----------------------
    def hide_ads(self):
        """
        Bu funksiya Agar ekranda qandaydir harakat bo'lsa reklamani yashirib, dasturni ko'rsatadi
        Bu funksiya main.py dagi (user_activity) funkiyasida chaqiriladi
        """

        self.ads_visible = False

        if hasattr(self, "vlc_player"):
            self.vlc_player.stop()
            self.vlc_player.release()

        if hasattr(self, "ads_frame"):
            self.ads_frame.destroy()
#==================


#------------------ Play AD --------------------------
    def play_ad(self):
        """
        Bu funksiya ekranga reklamani chiqaradi. Agar rasmlar bo'lsa har 5 senkunda rasmlarni
        o'tkazib ko'rsatadi, agar video bo'lsa (play_video_vlc) funksiyasi chaqiriladi.
        Bu funksiya (show_ads) va (next_ad) funksiyasida chaqirilgan
        """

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
#===================


#------------------- NEXT AD ------------------------
    def next_ad(self):
        """
        Bu funksiya keyingi reklamaga o'tqazadi
        Bu funksiya (play_ad) funksiyasida chaqirilgan
        """

        self.current_ad = (self.current_ad + 1) % len(self.ads_files)
        self.play_ad()
#=====================

    # ---------------- RIGHT ADS -----------------
    def show_right_ads(self):
        """
        Bu funksiya o'ng tarafdagi reklamani ko'rsatish uchun frame va Label yaratadi
        va main.py dagi RIGHT_ADS_FOLDER papkasidagi reklama fayllarini yuklaydi
        Bu funksiya main.py da chaqiriladi
        """

        self.right_frame = ctk.CTkFrame(self.app, fg_color="black", width=450, height=600)
        self.right_frame.place(x=650, y=800)

        self.right_label = tk.Label(self.right_frame, bg="black")
        self.right_label.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.right_files = [
            f for f in os.listdir(self.app.RIGHT_ADS_FOLDER)
            if f.lower().endswith((".jpg", ".png", ".mp4"))
        ]

        self.play_right_ad()
#===================


#---------------- PLAY RIGHT AD -----------------------
    def play_right_ad(self):
        """
        Bu funksiya o'ng tarafda reklamani chiqarib beradi.
            Agar reklama rasm bo'lsa har 5 sekunda rasmlarni almashtirib turadi,
            Agar reklama video bo'lsa (play_video_vlc) funksiyasini chqiradi
            Bu funksiya (show_right_ads)  va (play_right_ad) funksiyasi ichida chaqiriladi
        """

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
#====================


#---------------- NEXT RIGHT AD --------------------------
    def next_right_ad(self):
        """
        Bu funksiya keyingi reklamaga o'tkazish uchun ishlatiladi
        """

        self.current_right_ad = (self.current_right_ad + 1) % len(self.right_files)
        self.play_right_ad()
#=====================