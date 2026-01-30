import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageTk
import subprocess
import datetime
import time
import os
from ads import AdsManager
from timer import TimerManager
from qr import QRManager
from wifi import get_wifi_strength

# Colors
ROOT_COLOR = "#020617"
CENTER_FRAME_COLOR = "#0f172a"

# Global UI settings
ctk.set_appearance_mode("dark")       # "light" | "dark"
ctk.set_default_color_theme("blue")   # default theme


class CarWashApp(ctk.CTk):

    IDLE_TIME_SECONDS = 20  # ⏱ after 20 sec → ads
    ADS_FOLDER = "ads"  # images/videos here
    RIGHT_ADS_FOLDER = "right_ads"
    BOTTOM_ADS_FOLDER = "bottom_ads"
    CLICK_QR_FOLDER = "CLICK_QR_CODES"
    PAYME_QR_FOLDER = "PAYME_QR_CODES"
    UZUM_QR_FOLDER = "UZUM_QR_CODES"

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("Self Car Wash Vending Machine")
        self.attributes("-fullscreen", True)   # FULL SCREEN
        self.configure(bg="#000000")

        # Optional: disable window close (important for vending machines)
        self.protocol("WM_DELETE_WINDOW", self.disable_close)

        self.last_activity_time = time.time()
        self.ads = AdsManager(self)
        self.timer = TimerManager(self)
        self.qr = QRManager(self)

        self.bind_all("<Button>", self.user_activity)
        self.bind_all("<Motion>", self.user_activity)
        self.bind_all("<Key>", self.user_activity)

        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()

        print(f"Fullscreen resolution: {screen_w} x {screen_h}")

#------------ Load WiFi icons ----------------------------
        def load_wifi_icon(path):
            return ImageTk.PhotoImage(
                Image.open(path).resize((28, 28)).rotate(270, expand=True)
            )

        self.wifi_icons = {
            0: load_wifi_icon("icons/wifi_0.png"),
            1: load_wifi_icon("icons/wifi_1.png"),
            2: load_wifi_icon("icons/wifi_2.png"),
            3: load_wifi_icon("icons/wifi_3.png"),
            4: load_wifi_icon("icons/wifi_4.png"),
        }
#===========

#---------------- Load element --------------------------
        ICON_SIZE = (60, 60)  # Adjust size

        def load_icon(path, angle=270):
            img = Image.open(path).resize(ICON_SIZE)
            img = img.rotate(angle, expand=True)
            return ImageTk.PhotoImage(img)

        self.water_icon = load_icon("icons/water.png")
        self.pena_icon = load_icon("icons/pena.png")
        self.vosk_icon = load_icon("icons/vosk.png")
        self.nano_icon = load_icon("icons/nano.png")
        self.aktiv_ximiya_icon = load_icon("icons/aktiv ximiya.png")
        self.osmos_icon = load_icon("icons/osmos.png")
        self.pause_icon = load_icon("icons/pause.png")

        # Build UI
        self.build_ui2()
        self.build_status_bar()
        self.ads.check_idle()
        self.ads.show_right_ads()
        self.qr.show_qr()
        # self.ads.show_bottom_ad()

#----------- User activity -----------------------------
    def user_activity(self, event=None):
        self.last_activity_time = time.time()

        if self.ads.ads_visible:
            self.ads.hide_ads()
#===========

#-------------------- Add rotated text -----------------------------------
    def add_rotated_text(self, parent, text, color="white", size=26, x=20, y=20, width=40, height=80):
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
            angle=270  # <<< THIS IS THE KEY
        )
#==================

#----------------- Add icon -----------------------------------------------
    def add_icon(self, parent, icon, anchor="n", relx=0.5, rely=0.8):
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

    def build_ui2(self):
        self.root_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=ROOT_COLOR)
        self.root_frame.pack(fill="both", expand=True)

        # Center content
        self.center_frame = ctk.CTkFrame(
            self.root_frame,
            corner_radius=20,
            width=500, height=1040,
            fg_color=CENTER_FRAME_COLOR,
            bg_color=ROOT_COLOR
        )
        self.center_frame.place(x=1320, y=20)

        # -------------------------- Water -----------------------------------------
        self.water_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                       bg_color=ROOT_COLOR)
        self.water = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=550, fg_color=ROOT_COLOR,
                                  bg_color="white")
        self.water.place(x=1120, y=-30)
        self.water_back.place(x=1110, y=-20)
        self.add_rotated_text(self.water, "Suv", color="white", size=28)
        self.add_icon(self.water, self.water_icon)
        # ============

        # -------------------------- Pena ------------------------------------------
        self.pena_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                      bg_color=ROOT_COLOR)
        self.pena = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=550, fg_color=ROOT_COLOR,
                                 bg_color="white")
        self.pena.place(x=920, y=-30)
        self.pena_back.place(x=910, y=-20)
        self.add_rotated_text(self.pena, "Pena", color="white", size=28)
        self.add_icon(self.pena, self.pena_icon)
        # ============

        # -------------------------- Vosk ------------------------------------------
        self.vosk_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                      bg_color=ROOT_COLOR)
        self.vosk = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=550, fg_color=ROOT_COLOR,
                                 bg_color="white")
        self.vosk.place(x=720, y=-30)
        self.vosk_back.place(x=710, y=-20)
        self.add_rotated_text(self.vosk, "Vosk", color="white", size=28)
        self.add_icon(self.vosk, self.vosk_icon)
        # =============

        # -------------------------- Nano ------------------------------------------
        self.nano_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                      bg_color=ROOT_COLOR)
        self.nano = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=550, fg_color=ROOT_COLOR,
                                 bg_color="white")
        self.nano.place(x=520, y=-30)
        self.nano_back.place(x=510, y=-20)
        self.add_rotated_text(self.nano, "Nano", color="white", size=28)
        self.add_icon(self.nano, self.nano_icon)
        # ============

        # -------------------------- Aktiv Ximiya ------------------------------------------
        self.aktiv_ximiya_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550,
                                              fg_color="white", bg_color=ROOT_COLOR)
        self.aktiv_ximiya = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=550, fg_color=ROOT_COLOR,
                                         bg_color="white")
        self.aktiv_ximiya.place(x=320, y=-30)
        self.aktiv_ximiya_back.place(x=310, y=-20)
        self.add_rotated_text(self.aktiv_ximiya, "Aktiv ximiya", color="white", size=28)
        self.add_icon(self.aktiv_ximiya, self.aktiv_ximiya_icon)
        # ============

        #------------------------------- Osmos --------------------------------------------
        self.osmos_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                       bg_color=ROOT_COLOR)
        self.osmos = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=500, fg_color=ROOT_COLOR,
                                  bg_color="white")
        self.osmos.place(x=1120, y=620)
        self.osmos_back.place(x=1110, y=610)
        self.add_rotated_text(self.osmos, "Osmos", color="white", size=28)
        self.add_icon(self.osmos, self.osmos_icon, anchor="n", relx=0.5, rely=0.1)
        #==============

        #------------------------------- Pause ----------------------------------------------
        self.pause_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=120, height=550, fg_color="white",
                                       bg_color=ROOT_COLOR)
        self.pause = ctk.CTkFrame(self.root_frame, corner_radius=30, width=100, height=500, fg_color=ROOT_COLOR,
                                  bg_color="white")
        self.pause.place(x=320, y=620)
        self.pause_back.place(x=310, y=610)
        self.add_rotated_text(self.pause, "Pause", color="white", size=28)
        self.add_icon(self.pause, self.pause_icon, anchor="n", relx=0.5, rely=0.1)

    #--------------- Update Time -----------------------------
    def update_time(self):
        now = datetime.datetime.now().strftime("%H:%M")
        self.time_canvas.itemconfig(self.time_text_id, text=now)
        self.after(1000, self.update_time)
    #==============

#--------------- Update WiFi ----------------------------------
    def update_wifi(self):
        level = get_wifi_strength()
        self.wifi_label.configure(image=self.wifi_icons[level])
        self.after(5000, self.update_wifi)  # every 5 sec
#==============

    #-------------- Build WiFi, Time, Language bar ----------------------------------------
    def build_status_bar(self):

        # WiFi icon
        self.wifi_label = ctk.CTkLabel(self.root_frame, image=self.wifi_icons[0], text="", bg_color=ROOT_COLOR)
        self.wifi_label.place(x=1890, y=880)

        # # Time
        self.time_canvas = tk.Canvas(self.root_frame, width=40, height=80, bg=ROOT_COLOR, highlightthickness=0)
        self.time_canvas.place(x=1882, y=920)
        self.time_text_id = self.time_canvas.create_text(20, 40, text="00:00", fill="white", font=("Arial", 18, "bold"), angle=270)

        # Language
        self.wifi_label = ctk.CTkLabel(self.root_frame, image=self.wifi_icons[0], text="", bg_color=ROOT_COLOR)
        self.wifi_label.place(x=1890, y=880)

        # Time
        self.lang_canvas = tk.Canvas(self.root_frame, width=40, height=80, bg=ROOT_COLOR, highlightthickness=0)
        self.lang_canvas.place(x=1882, y=990)

        self.lang_text_id = self.lang_canvas.create_text(20, 40, text="UZ", fill="white", font=("Arial", 18, "bold"), angle=270)

        self.update_time()
        self.update_wifi()
#==================

# ================= CENTER SCREEN CONTENT =================
        # Title / Selected mode
        # Center screen main text (READY / TIMER)
        self.center_canvas = tk.Canvas(self.center_frame, bg=CENTER_FRAME_COLOR, highlightthickness=0)
        self.center_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.center_text_id = self.center_canvas.create_text(250, 520,text="READY", fill="white", font=("Arial", 210, "bold"), angle=270)
#=================

        # START button
        self.start_btn = ctk.CTkButton(self.center_frame, text="START", width=160, height=50, font=("Arial", 22, "bold"), command=self.timer.start_timer)
        self.start_btn.place(relx=0.3, rely=0.9, anchor="center")

        # RESET button
        self.reset_btn = ctk.CTkButton(self.center_frame, text="RESET",width=160, height=50, font=("Arial", 22, "bold"), fg_color="#7f1d1d", hover_color="#991b1b", command=self.timer.reset_timer)
        self.reset_btn.place(relx=0.7, rely=0.9, anchor="center")


    def disable_close(self):
        """Disable Alt+F4 or window close"""
        pass


if __name__ == "__main__":
    app = CarWashApp()
    app.mainloop()
