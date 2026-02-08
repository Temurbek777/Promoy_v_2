""" Promoy sam moyka 2chi versiya Desktop App bilan chiqarilgan.

"""

import customtkinter as ctk
import time
from ads import AdsManager
from timer import TimerManager
from qr import QRManager
from admin import AdminManager
from status_bar import StatusBarManager
from text_utils import add_rotated_text
from icon_utils import add_icon, load_icon
from path_utils import asset


# Global UI settings
ctk.set_appearance_mode("dark")       # "light" | "dark"
ctk.set_default_color_theme("blue")   # default theme


class CarWashApp(ctk.CTk):
    """ Asosiy class CarWashApp Custom Tkinter asosida yozilgan """
    IDLE_TIME_SECONDS = 20  # ⏱ after 20 sec → ads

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
        self.admin = AdminManager(self)
        self.status_bar = StatusBarManager(self)

        self.bind_all("<Button>", self.user_activity)
        self.bind_all("<Motion>", self.user_activity)
        self.bind_all("<Key>", self.user_activity)

        self.ADS_FOLDER = asset("ads")  # images/videos here
        self.RIGHT_ADS_FOLDER = asset("right_ads")
        self.BOTTOM_ADS_FOLDER = asset("bottom_ads")
        self.CLICK_QR_FOLDER = asset("CLICK_QR_CODES")
        self.PAYME_QR_FOLDER = asset("PAYME_QR_CODES")
        self.UZUM_QR_FOLDER = asset("UZUM_QR_CODES")

        self.ROOT_COLOR = "#020617"
        self.CENTER_FRAME_COLOR = "#0f172a"

        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()

        print(f"Fullscreen resolution: {screen_w} x {screen_h}")

        self.wifi_icons = {
            0: load_icon("icons/wifi_0.png", 0, 28, 28),
            1: load_icon("icons/wifi_1.png", 0, 28, 28),
            2: load_icon("icons/wifi_2.png", 0, 28, 28),
            3: load_icon("icons/wifi_3.png", 0, 28, 28),
            4: load_icon("icons/wifi_4.png", 0, 28, 28),
        }
#===========

        self.water_icon = load_icon("icons/water.png")
        self.pena_icon = load_icon("icons/pena.png")
        self.vosk_icon = load_icon("icons/vosk.png")
        self.nano_icon = load_icon("icons/nano.png")
        self.aktiv_ximiya_icon = load_icon("icons/aktiv ximiya.png")
        self.osmos_icon = load_icon("icons/osmos.png")
        self.pause_icon = load_icon("icons/pause.png")
        self.settings_icon = load_icon("icons/settings.png", 270, 30, 30)

        # Build UI
        self.build_ui2()
        self.status_bar.build_status_bar()
        self.ads.check_idle()
        self.ads.show_right_ads()
        self.qr.show_qr()
        self.admin.on_settings_click()

        self.center_canvas = self.status_bar.center_canvas
        self.center_text_id = self.status_bar.center_text_id

#----------- User activity -----------------------------
    def user_activity(self, event=None):
        """
            Bu funksiya agar user ekranga tegsa yoki knopkani bossa reklamani
            yopadi
        """
        self.last_activity_time = time.time()

        if self.ads.ads_visible:
            self.ads.hide_ads()
#===========

    def build_ui2(self):
        """
        Bu funksiya desktop appda asosiy oynani yaratadi, ya'ni barcha elementlar
        suv, pena, vosk, pena, aktiv ximiya, osmos, pause yozuvlarini yaratadi
        """

        # Asosiy frame shu, barcha elementlar shu frameda (water, pena, vosk, aktiv ximiya, osmos, pause)
        self.root_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=self.ROOT_COLOR)
        self.root_frame.pack(fill="both", expand=True)

        # Bu frame ekranda Yozuv ko'rsatish uchun qo'yilgan. Bu frame
        # timerni, pulni va boshqa malumotlarni ko'rsatadi.
        self.center_frame = ctk.CTkFrame(self.root_frame, corner_radius=20, width=1040, height=500,
            fg_color=self.CENTER_FRAME_COLOR,
            bg_color=self.ROOT_COLOR
        )
        self.center_frame.place(x=20, y=50)

        # -------------------------- Water -----------------------------------------
        self.water_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                       bg_color=self.ROOT_COLOR)
        self.water = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                  bg_color="white")
        self.water.place(x=-30, y=620)
        self.water_back.place(x=-20, y=610)
        add_rotated_text(self.water, "Suv", color="white", size=28)
        add_icon(self.water, self.water_icon)
        # ============

        # -------------------------- Pena ------------------------------------------
        self.pena_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                      bg_color=self.ROOT_COLOR)
        self.pena = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                 bg_color="white")
        self.pena.place(x=-30, y=820)
        self.pena_back.place(x=-20, y=810)
        add_rotated_text(self.pena, "Pena", color="white", size=28)
        add_icon(self.pena, self.pena_icon)
        # ============

        # -------------------------- Vosk ------------------------------------------
        self.vosk_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                      bg_color=self.ROOT_COLOR)
        self.vosk = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                 bg_color="white")
        self.vosk.place(x=-30, y=1020)
        self.vosk_back.place(x=-20, y=1010)
        add_rotated_text(self.vosk, "Vosk", color="white", size=28)
        add_icon(self.vosk, self.vosk_icon)
        # =============

        # -------------------------- Nano ------------------------------------------
        self.nano_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                      bg_color=self.ROOT_COLOR)
        self.nano = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                 bg_color="white")
        self.nano.place(x=-30, y=1220)
        self.nano_back.place(x=-20, y=1210)
        add_rotated_text(self.nano, "Nano", color="white", size=28)
        add_icon(self.nano, self.nano_icon)
        # ============

        # -------------------------- Aktiv Ximiya ------------------------------------------
        self.aktiv_ximiya_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120,
                                              fg_color="white", bg_color=self.ROOT_COLOR)
        self.aktiv_ximiya = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                         bg_color="white")
        self.aktiv_ximiya.place(x=-30, y=1420)
        self.aktiv_ximiya_back.place(x=-20, y=1410)
        add_rotated_text(self.aktiv_ximiya, "Aktiv ximiya", color="white", size=28)
        add_icon(self.aktiv_ximiya, self.aktiv_ximiya_icon)
        # ============

        #------------------------------- Osmos --------------------------------------------
        self.osmos_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                       bg_color=self.ROOT_COLOR)
        self.osmos = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                  bg_color="white")
        self.osmos.place(x=620, y=620)
        self.osmos_back.place(x=610, y=610)
        add_rotated_text(self.osmos, "Osmos", color="white", size=28)
        add_icon(self.osmos, self.osmos_icon, anchor="w", relx=0.05, rely=0.5)
        #==============

        #------------------------------- Pause ----------------------------------------------
        self.pause_back = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=120, fg_color="white",
                                       bg_color=self.ROOT_COLOR)
        self.pause = ctk.CTkFrame(self.root_frame, corner_radius=30, width=550, height=100, fg_color=self.ROOT_COLOR,
                                  bg_color="white")
        self.pause.place(x=620, y=1420)
        self.pause_back.place(x=610, y=1410)
        add_rotated_text(self.pause, "Pause", color="white", size=28)
        add_icon(self.pause, self.pause_icon, anchor="w", relx=0.05, rely=0.5)

    def disable_close(self):
        """Disable Alt+F4 or window close"""
        pass


if __name__ == "__main__":
    app = CarWashApp()
    app.mainloop()
