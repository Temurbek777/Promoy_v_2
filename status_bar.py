import customtkinter as ctk
import tkinter as tk
import datetime

from wifi import get_wifi_strength

class StatusBarManager:
    """
    This is Status bar manager to show the time, wifi status and language
    """

    def __init__(self, app):
        self.app = app
        self.wifi_label = ""
        self.time_canvas = ""
        self.lang_canvas = ""
        self.time_text_id = 0
        self.lang_text_id = 0
        self.settings_icon = ""
        self.center_canvas = ""
        self.center_text_id = 0
        self.start_btn = ""
        self.reset_btn = ""
        self.scroll_btn = ""


#--------------- Update Time -----------------------------
    def update_time(self):
        """
        Bu funksiya ekranda vaqtni ko'rsatadi
        """

        now = datetime.datetime.now().strftime("%H:%M")
        self.time_canvas.itemconfig(self.time_text_id, text=now)
        self.app.after(1000, self.update_time)
    #==============

#--------------- Update WiFi ----------------------------------
    def update_wifi(self):
        """
        Bu funksiya ekranda wifi iconkasini ko'rsatadi
        Bu funksiya build_status_bar funksiyasida chqirilgan
        """

        level = get_wifi_strength()
        self.wifi_label.configure(image=self.app.wifi_icons[level])
        self.app.after(5000, self.update_wifi)  # every 5 sec
#==============

#-------------- Build WiFi, Time, Language bar ----------------------------------------
    def build_status_bar(self):
        """
        Bu funksiya ekranda nastroyka, wifi, vaqt, tilni ko'rsatadi
        Bu funksiya main.py ichida chqirilgan
        """
        # WiFi icon
        self.wifi_label = ctk.CTkLabel(self.app.root_frame, image=self.app.wifi_icons[0], text="", bg_color=self.app.ROOT_COLOR)
        self.wifi_label.place(x=900, y=5)

        # # Time
        self.time_canvas = tk.Canvas(self.app.root_frame, width=80, height=40, bg=self.app.ROOT_COLOR, highlightthickness=0)
        self.time_canvas.place(x=935, y=0)
        self.time_text_id = self.time_canvas.create_text(40, 20, text="00:00", fill="white", font=("Arial", 18, "bold"), angle=0)

        # Language
        self.lang_canvas = tk.Canvas(self.app.root_frame, width=80, height=40, bg=self.app.ROOT_COLOR, highlightthickness=0)
        self.lang_canvas.place(x=1020, y=0)

        self.lang_text_id = self.lang_canvas.create_text(20, 20, text="UZ", fill="white", font=("Arial", 18, "bold"), angle=0)


        # Settings
        self.settings_icon = ctk.CTkButton(self.app, image=self.app.settings_icon, text="", width=10, height=10, fg_color=self.app.ROOT_COLOR, hover_color="#1e293b", command=self.app.admin.on_settings_click)
        self.settings_icon.place(x=850, y=0)  # adjust near WiFi

        self.update_time()
        self.update_wifi()
#==================

# ================= CENTER SCREEN CONTENT =================
        # Title / Selected mode
        # Center screen main text (READY / TIMER)


        self.center_canvas = tk.Canvas(self.app.center_frame, bg=self.app.CENTER_FRAME_COLOR, highlightthickness=0)
        self.center_canvas.place(relx=0, rely=0, relwidth=1, relheight=1, anchor="nw")

        self.center_canvas.update_idletasks()

        w = self.center_canvas.winfo_width()
        h = self.center_canvas.winfo_height()

        self.center_text_id = self.center_canvas.create_text(w // 2, h // 2,text="", fill="white", font=("Arial", 210, "bold"), angle=0)
#=================

        # START button
        self.start_btn = ctk.CTkButton(self.app.center_frame, text="START", width=160, height=50, font=("Arial", 22, "bold"), command=self.app.timer.start_timer)
        self.start_btn.place(relx=0.3, rely=0.9, anchor="center")

        # RESET button
        self.reset_btn = ctk.CTkButton(self.app.center_frame, text="RESET",width=160, height=50, font=("Arial", 22, "bold"), fg_color="#7f1d1d", hover_color="#991b1b", command=self.app.timer.reset_timer)
        self.reset_btn.place(relx=0.7, rely=0.9, anchor="center")

        self.scroll_btn = ctk.CTkButton(
            self.app.center_frame,
            text="SCROLL",
            width=160,
            height=50,
            font=("Arial", 22, "bold"),
            fg_color="#1d4ed8",
            hover_color="#2563eb",
            command=lambda: self.app.timer.start_scrolling_text("WASH IN PROGRESS")
        )

        self.scroll_btn.place(relx=0.5, rely=0.8, anchor="center")
