"""             Admin  panel moduli
Admin panel moyka narxlarini, bonuslarni, tekstlarni, soatni, tarmoqni va boshqa narsalarni o'zgartirish
uchun kerak. Admin moduli main.py da ishlatilgan. Admin oynaga kirish uchun parol teriladi.

"""

import customtkinter as ctk

class AdminManager:
    def __init__(self, app):
        self.app = app
        self.settings_click_count = 0

        self.ADMIN_BG_COLOR = "#020617"
        self.FRAME_BG_COLOR = "#081c24"
        self.TITLE_TEXT_COLOR = "#3b82f6"
        self.LABEL_TEXT_COLOR = "#cbd5e1"


#------------------ BUILD ADMIN UI ----------------------------------------------------
    def build_admin_ui(self):
        """
        Admin oynani yaratish uchun ishlatiladigan funksiya. Admin oynada
         moyka narxlarini, bonusni, tekstni, tarmoqni, soatni o'zgartirsa bo'ladi.
         Bu funksiya (open_admin_panel) funksiyasi ichida chaqirilgan
         """
        container = ctk.CTkFrame(self.admin_window, fg_color=self.ADMIN_BG_COLOR)
        container.pack(fill="both", expand=True, padx=0, pady=0)

#------------------------------------ Mixture price-------------------------------------
        # Mixture frame
        frame_mixture = ctk.CTkFrame(container, corner_radius=20, width=500, height=550, fg_color=self.FRAME_BG_COLOR)
        frame_mixture.place(x=20, y=20)
        frame_mixture.pack_propagate(False)
        mixture_lbl = ctk.CTkLabel(frame_mixture, text="Mixture Price", font=("Arial", 18, "bold"), text_color=self.TITLE_TEXT_COLOR)
        mixture_lbl.place(x=200, y=20)

        # water price
        water_lbl = ctk.CTkLabel(frame_mixture, text="Suv:", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        water_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        water_lbl.place(x=20, y=50)
        water_entry.place(x=20, y=80)
        #-------

        # pena price
        pena_lbl = ctk.CTkLabel(frame_mixture, text="Pena:", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        pena_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        pena_lbl.place(x=20, y=110)
        pena_entry.place(x=20, y=140)
        #-------

        # vosk price
        vosk_lbl = ctk.CTkLabel(frame_mixture, text="Vosk:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        vosk_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        vosk_lbl.place(x=20, y=170)
        vosk_entry.place(x=20, y=200)
        # -------

        # nano price
        nano_lbl = ctk.CTkLabel(frame_mixture, text="Nano:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        nano_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        nano_lbl.place(x=20, y=230)
        nano_entry.place(x=20, y=260)
        # -------

        # ximiya price
        ximiya_lbl = ctk.CTkLabel(frame_mixture, text="Ximiya:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        ximiya_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        ximiya_lbl.place(x=20, y=290)
        ximiya_entry.place(x=20, y=320)
        # -------

        # osmos price
        osmos_lbl = ctk.CTkLabel(frame_mixture, text="Osmos:", font=("Arial", 14, "bold"),
                                  text_color=self.LABEL_TEXT_COLOR)
        osmos_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        osmos_lbl.place(x=20, y=350)
        osmos_entry.place(x=20, y=380)
        # -------

        # magic price
        magic_lbl = ctk.CTkLabel(frame_mixture, text="Magic:", font=("Arial", 14, "bold"),
                                 text_color=self.LABEL_TEXT_COLOR)
        magic_entry = ctk.CTkEntry(frame_mixture, placeholder_text="Value", width=450)

        magic_lbl.place(x=20, y=410)
        magic_entry.place(x=20, y=440)
        # -------

        mixture_save_btn = ctk.CTkButton(frame_mixture, text="Save")
        mixture_save_btn.place(x=200, y=500)

#=============================================


#---------------------------------- Daily Bonuses --------------------------------------
        # Bonus frame
        bonus_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=550, fg_color=self.FRAME_BG_COLOR)
        bonus_frame.place(x=540, y=20)
        bonus_frame.pack_propagate(False)
        bonus_lbl = ctk.CTkLabel(bonus_frame, text="Daily Bonuses", font=("Arial", 18, "bold"),
                                   text_color=self.TITLE_TEXT_COLOR)
        bonus_lbl.place(x=200, y=20)

        # monday bonus
        monday_lbl = ctk.CTkLabel(bonus_frame, text="Monday:", font=("Arial", 14, "bold"),
                                 text_color=self.LABEL_TEXT_COLOR)
        monday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        monday_lbl.place(x=20, y=50)
        monday_entry.place(x=20, y=80)
        # -------

        # tuesday bonus
        tuesday_lbl = ctk.CTkLabel(bonus_frame, text="Tuesday:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        tuesday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        tuesday_lbl.place(x=20, y=110)
        tuesday_entry.place(x=20, y=140)
        # -------

        # wednesday bonus
        wednesday_lbl = ctk.CTkLabel(bonus_frame, text="Wednesday:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        wednesday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        wednesday_lbl.place(x=20, y=170)
        wednesday_entry.place(x=20, y=200)
        # -------

        # thursday bonus
        thursday_lbl = ctk.CTkLabel(bonus_frame, text="Thursday:", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        thursday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        thursday_lbl.place(x=20, y=230)
        thursday_entry.place(x=20, y=260)
        # -------

        # friday bonus
        friday_lbl = ctk.CTkLabel(bonus_frame, text="Friday:", font=("Arial", 14, "bold"),
                                  text_color=self.LABEL_TEXT_COLOR)
        friday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        friday_lbl.place(x=20, y=290)
        friday_entry.place(x=20, y=320)
        # -------

        # saturday bonus
        saturday_lbl = ctk.CTkLabel(bonus_frame, text="Saturday:", font=("Arial", 14, "bold"),
                                 text_color=self.LABEL_TEXT_COLOR)
        saturday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        saturday_lbl.place(x=20, y=350)
        saturday_entry.place(x=20, y=380)
        # -------

        # sunday bonus
        sunday_lbl = ctk.CTkLabel(bonus_frame, text="Sunday:", font=("Arial", 14, "bold"),
                                 text_color=self.LABEL_TEXT_COLOR)
        sunday_entry = ctk.CTkEntry(bonus_frame, placeholder_text="Value", width=450)

        sunday_lbl.place(x=20, y=410)
        sunday_entry.place(x=20, y=440)
        # -------

        bonus_save_btn = ctk.CTkButton(bonus_frame, text="Save")
        bonus_save_btn.place(x=200, y=500)

    # =============================================

#------------------------- Money | Bonus | Active --------------------------------------
        # money | bonus | active frame
        mba_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=500, fg_color=self.FRAME_BG_COLOR)
        mba_frame.place(x=20, y=600)
        mba_frame.pack_propagate(False)
        mba_lbl = ctk.CTkLabel(mba_frame, text="Money | Bonus | Active", font=("Arial", 18, "bold"))
        mba_lbl.place(x=150, y=20)

#------------------- mba1 ----------------------------------------------------
        lbl_1 = ctk.CTkLabel(mba_frame, text="1.", font=("Arial", 14, "bold"))
        entry_1 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=70)
        entry_1_1 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=40)
        check_1 = ctk.CTkCheckBox(mba_frame, width=30, text="")

        lbl_1.place(x=20, y=80)
        entry_1.place(x=40, y=80)
        entry_1_1.place(x=120, y=80)
        check_1.place(x=170, y=80)
        # ----------

# ------------------- mba2 ----------------------------------------------------
        lbl_2 = ctk.CTkLabel(mba_frame, text="2.", font=("Arial", 14, "bold"))
        entry_2 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=70)
        entry_2_2 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=40)
        check_2 = ctk.CTkCheckBox(mba_frame, width=30, text="")

        lbl_2.place(x=20, y=110)
        entry_2.place(x=40, y=110)
        entry_2_2.place(x=120, y=110)
        check_2.place(x=170, y=110)
        # ----------

        # ------------------- mba3 ----------------------------------------------------
        lbl_3 = ctk.CTkLabel(mba_frame, text="3.", font=("Arial", 14, "bold"))
        entry_3 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=70)
        entry_3_3 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=40)
        check_3 = ctk.CTkCheckBox(mba_frame, width=30, text="")

        lbl_3.place(x=20, y=140)
        entry_3.place(x=40, y=140)
        entry_3_3.place(x=120, y=140)
        check_3.place(x=170, y=140)
        # ----------

        # ------------------- mba4 ----------------------------------------------------
        lbl_4 = ctk.CTkLabel(mba_frame, text="4.", font=("Arial", 14, "bold"))
        entry_4 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=70)
        entry_4_4 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=40)
        check_4 = ctk.CTkCheckBox(mba_frame, width=30, text="")

        lbl_4.place(x=20, y=170)
        entry_4.place(x=40, y=170)
        entry_4_4.place(x=120, y=170)
        check_4.place(x=170, y=170)
        # ----------

        # ------------------- mba5 ----------------------------------------------------
        lbl_5 = ctk.CTkLabel(mba_frame, text="5.", font=("Arial", 14, "bold"))
        entry_5 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=70)
        entry_5_5 = ctk.CTkEntry(mba_frame, placeholder_text="0", width=40)
        check_5 = ctk.CTkCheckBox(mba_frame, width=30, text="")

        lbl_5.place(x=20, y=200)
        entry_5.place(x=40, y=200)
        entry_5_5.place(x=120, y=200)
        check_5.place(x=170, y=200)
        # ----------

        # -------- MBA save button ------------------------
        mba_save_btn = ctk.CTkButton(mba_frame, text="Save")
        mba_save_btn.place(x=200, y=250)
        # -------------

#==================


# --------------------------------------- Display Text --------------------------------------
        # Display text frame
        display_txt_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=500, fg_color=self.FRAME_BG_COLOR)
        display_txt_frame.place(x=540, y=600)
        display_txt_frame.pack_propagate(False)
        display_txt_lbl = ctk.CTkLabel(display_txt_frame, text="Display Text", font=("Arial", 18, "bold"))
        display_txt_lbl.place(x=180, y=20)

        # ------------------- line 1 ----------------------------------------------------
        line1_lbl = ctk.CTkLabel(display_txt_frame, text="Line1:", font=("Arial", 14, "bold"))
        line1_entry = ctk.CTkEntry(display_txt_frame, placeholder_text="", width=450)
        line1_check = ctk.CTkCheckBox(display_txt_frame, width=30, text="Scoll")

        line1_lbl.place(x=20, y=80)
        line1_entry.place(x=20, y=110)
        line1_check.place(x=20, y=140)
        # ----------

        # ------------------- line 2 ----------------------------------------------------
        line2_lbl = ctk.CTkLabel(display_txt_frame, text="Line2:", font=("Arial", 14, "bold"))
        line2_entry = ctk.CTkEntry(display_txt_frame, placeholder_text="", width=450)
        line2_check = ctk.CTkCheckBox(display_txt_frame, width=30, text="Scoll")

        line2_lbl.place(x=20, y=170)
        line2_entry.place(x=20, y=200)
        line2_check.place(x=20, y=230)
        # ----------

        # ------------------- pause ----------------------------------------------------
        pause_lbl = ctk.CTkLabel(display_txt_frame, text="Pause:", font=("Arial", 14, "bold"))
        pause_entry = ctk.CTkEntry(display_txt_frame, placeholder_text="", width=450)
        pause_check = ctk.CTkCheckBox(display_txt_frame, width=30, text="Scoll")

        pause_lbl.place(x=20, y=260)
        pause_entry.place(x=20, y=290)
        pause_check.place(x=20, y=320)
        # ----------

        # ------------------- speed ----------------------------------------------------
        speed_lbl = ctk.CTkLabel(display_txt_frame, text="Speed:", font=("Arial", 14, "bold"))
        speed_entry = ctk.CTkEntry(display_txt_frame, placeholder_text="", width=450)
        speed_measure_lbl = ctk.CTkLabel(display_txt_frame, text="(ms):", font=("Arial", 14, "bold"))

        speed_lbl.place(x=20, y=350)
        speed_entry.place(x=20, y=380)
        speed_measure_lbl.place(x=20, y=410)
        # ----------

        # -------- Display Text save button ---------------------
        display_txt_save_btn = ctk.CTkButton(display_txt_frame, text="Save")
        display_txt_save_btn.place(x=200, y=450)
        # ----------

# ==================


# ---------------------------------- Network --------------------------------------
        # network frame
        network_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=550, fg_color=self.FRAME_BG_COLOR)
        network_frame.place(x=20, y=1130)
        network_frame.pack_propagate(False)
        network_lbl = ctk.CTkLabel(network_frame, text="Network", font=("Arial", 18, "bold"),
                                 text_color=self.TITLE_TEXT_COLOR)
        network_lbl.place(x=200, y=20)

        # admin Phone
        admin_phone_lbl = ctk.CTkLabel(network_frame, text="Admin Phone:", font=("Arial", 14, "bold"),
                                  text_color=self.LABEL_TEXT_COLOR)
        admin_phone_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        admin_phone_lbl.place(x=20, y=50)
        admin_phone_entry.place(x=20, y=80)
        # -------

        # WiFi SSID
        wifi_ssid_lbl = ctk.CTkLabel(network_frame, text="WiFi SSID:", font=("Arial", 14, "bold"),
                                  text_color=self.LABEL_TEXT_COLOR)
        wifi_ssid_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        wifi_ssid_lbl.place(x=20, y=110)
        wifi_ssid_entry.place(x=20, y=140)
        # -------

        # WiFi password
        wifi_password_lbl = ctk.CTkLabel(network_frame, text="WiFi Password:", font=("Arial", 14, "bold"),
                                  text_color=self.LABEL_TEXT_COLOR)
        wifi_password_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        wifi_password_lbl.place(x=20, y=170)
        wifi_password_entry.place(x=20, y=200)
        # -------

        # APN
        apn_lbl = ctk.CTkLabel(network_frame, text="APN:", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        apn_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        apn_lbl.place(x=20, y=230)
        apn_entry.place(x=20, y=260)
        # -------

        # -------- network save button ---------------------
        network_save_btn = ctk.CTkButton(network_frame, text="Save")
        network_save_btn.place(x=200, y=300)
        # ----------

        # IMEI
        imei_lbl = ctk.CTkLabel(network_frame, text="IMEI", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        imei_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        imei_lbl.place(x=20, y=330)
        imei_entry.place(x=20, y=360)
        # -------

        # PASS
        pass_lbl = ctk.CTkLabel(network_frame, text="PASS", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        pass_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        pass_lbl.place(x=20, y=390)
        pass_entry.place(x=20, y=420)
        # -------

        # KEYx
        keyx_lbl = ctk.CTkLabel(network_frame, text="KEYx", font=("Arial", 14, "bold"),
                                text_color=self.LABEL_TEXT_COLOR)
        keyx_entry = ctk.CTkEntry(network_frame, placeholder_text="", width=450)

        keyx_lbl.place(x=20, y=450)
        keyx_entry.place(x=20, y=480)
        # -------
#=====================


# ---------------------------------- Clock and Start/End Time--------------------------------------
        # clock frame
        clock_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=550, fg_color=self.FRAME_BG_COLOR)
        clock_frame.place(x=540, y=1130)
        clock_frame.pack_propagate(False)
        clock_lbl = ctk.CTkLabel(clock_frame, text="Clock", font=("Arial", 18, "bold"), text_color=self.TITLE_TEXT_COLOR)
        clock_lbl.place(x=200, y=20)

        # hh:mm
        hh_mm_lbl = ctk.CTkLabel(clock_frame, text="hh:mm", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        hh_mm_lbl.place(x=20, y=50)

        time_lbl = ctk.CTkLabel(clock_frame, text="Time:", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        hour_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)
        colon_lbl = ctk.CTkLabel(clock_frame, text=":", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        minute_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)

        time_lbl.place(x=50, y=80)
        hour_entry.place(x=90, y=80)
        colon_lbl.place(x=170, y=80)
        minute_entry.place(x=180, y=80)
        # -------

        # dd/mm/yy
        d_m_y_lbl = ctk.CTkLabel(clock_frame, text="dd/mm/yy", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        d_m_y_lbl.place(x=20, y=110)

        day_lbl = ctk.CTkLabel(clock_frame, text="Day:", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        day_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)
        slash_lbl = ctk.CTkLabel(clock_frame, text="/", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        month_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)
        slash_lbl2 = ctk.CTkLabel(clock_frame, text="/", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        year_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)

        day_lbl.place(x=50, y=140)
        day_entry.place(x=90, y=140)
        slash_lbl.place(x=170, y=140)
        month_entry.place(x=180, y=140)
        slash_lbl2.place(x=260, y=140)
        year_entry.place(x=270, y=140)
        # --------

        # Start/End Time
        start_end_lbl = ctk.CTkLabel(clock_frame, text="Start/End Time", font=("Arial", 18, "bold"), text_color=self.TITLE_TEXT_COLOR)
        start_end_lbl.place(x=200, y=190)

        # hh:mm
        hh_mm2_lbl = ctk.CTkLabel(clock_frame, text="hh:mm", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        hh_mm2_lbl.place(x=20, y=220)

        # Start
        start_lbl = ctk.CTkLabel(clock_frame, text="Start:", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        start_hour_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)
        start_colon_lbl = ctk.CTkLabel(clock_frame, text=":", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        start_minute_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)

        start_lbl.place(x=50, y=250)
        start_hour_entry.place(x=90, y=250)
        start_colon_lbl.place(x=170, y=250)
        start_minute_entry.place(x=180, y=250)
        # -------

        # End
        end_lbl = ctk.CTkLabel(clock_frame, text="End:", font=("Arial", 14, "bold"),
                                 text_color=self.LABEL_TEXT_COLOR)
        end_hour_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)
        end_colon_lbl = ctk.CTkLabel(clock_frame, text=":", font=("Arial", 14, "bold"),
                                       text_color=self.LABEL_TEXT_COLOR)
        end_minute_entry = ctk.CTkEntry(clock_frame, placeholder_text="", width=70)

        end_lbl.place(x=50, y=340)
        end_hour_entry.place(x=90, y=340)
        end_colon_lbl.place(x=170, y=340)
        end_minute_entry.place(x=180, y=340)
        # -------

        # Active
        active = ctk.CTkCheckBox(clock_frame, width=30, text="Active")
        active.place(x=20, y=390)
        # --------

        # -------- Clock save button ---------------------
        clock_save_btn = ctk.CTkButton(clock_frame, text="Save")
        clock_save_btn.place(x=200, y=430)
        # ----------

        other_settings_btn = ctk.CTkButton(
            container,
            text="Other Settings",
            width=180,
            height=40,
            font=("Arial", 16, "bold"),
            command=self.open_other_settings
        )
        other_settings_btn.place(x=20, y=1700)



#----------------- OPEN ADMIN PANEL ----------------------------------------------------
    def open_admin_panel(self):
        """
        Admin panelni ochadi
        BU funksiya (check_admin_password) funksiyasi ichida chaqiriladi
        """

        self.admin_window = ctk.CTkToplevel(self.app)
        self.admin_window.title("Admin Panel")
        self.admin_window.geometry("900x900")
        self.admin_window.attributes("-fullscreen", True)
        self.admin_window.attributes("-topmost", True)

        self.build_admin_ui()
#===================

    def center_window(self, window, width, height):
        """
        Bu funksiya Password Panelini ekranni o'rtasida paydo bo'lishi ta'minlaydi
        Bu funksiya (ask_admin_password) funksiyasi ichida chaqiriladi
        """

        self.app.update_idletasks()

        # Main window position & size
        main_x = self.app.winfo_x()
        main_y = self.app.winfo_y()
        main_w = self.app.winfo_width()
        main_h = self.app.winfo_height()

        # Calculate center position
        x = main_x + (main_w // 2) - (width // 2)
        y = main_y + (main_h // 2) - (height // 2)

        window.geometry(f"{width}x{height}+{x}+{y}")


    def on_pin_press(self, value):
        """
        Bu funksiya Password Panelga kiritilgan parolni tekshiradi va tog'ri bo'lsa Admin panelni ochadi
        Bu funksiya (aslk_admin_passwordda) chaqiriladi
        """

        if value == "⌫":
            self.entered_pin = self.entered_pin[:-1]
        elif value == "OK":
            if self.entered_pin == "1234":
                self.pw_window.destroy()
                self.open_admin_panel()
            else:
                self.entered_pin = ""
        else:
            if len(self.entered_pin) < 4:
                self.entered_pin += value

        self.pin_label.configure(text=" ".join("●" * len(self.entered_pin)))

    def ask_admin_password(self):
        """
        Bu funksiya Password panelni chiqaradi
        Bu funksiya (on_settings_click) funksiyasida chaqiriladi
        """

        self.entered_pin = ""

        self.pw_window = ctk.CTkToplevel(self.app)
        self.pw_window.withdraw()
        self.pw_window.attributes("-topmost", True)
        self.center_window(self.pw_window, 360, 420)
        # 🔥 FORCE TK TO DRAW WINDOW FIRST
        self.pw_window.update_idletasks()

        # ✅ DELAY GRAB SLIGHTLY
        self.pw_window.after(10, self.pw_window.grab_set)

        frame = ctk.CTkFrame(self.pw_window, corner_radius=20)
        frame.pack(expand=True, fill="both", padx=20, pady=20)

        self.pin_label = ctk.CTkLabel(
            frame,
            text="● ● ● ●",
            font=("Arial", 32, "bold")
        )
        self.pin_label.pack(pady=20)

        keypad = ctk.CTkFrame(frame)
        keypad.pack()

        buttons = [
            "1", "2", "3",
            "4", "5", "6",
            "7", "8", "9",
            "⌫", "0", "OK"
        ]

        for i, val in enumerate(buttons):
            btn = ctk.CTkButton(
                keypad,
                text=val,
                width=80,
                height=60,
                command=lambda v=val: self.on_pin_press(v)
            )
            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6)

        self.pw_window.deiconify()

    # --------------- Click on Settings ----------------------------
    def on_settings_click(self):
        """
        Bu funksiya settings_icon konpkasini 5 marta bosganda Password Panelni charidai
        Bu funksiya main.py dagi settings_icon knopkasida chaqiriladi
        """

        self.settings_click_count += 1
        self.app.after(2000, self.reset_settings_counter)

        if self.settings_click_count >= 5:
            self.settings_click_count = 0
            self.ask_admin_password()

    def reset_settings_counter(self):
        """Bu funksiya settings_icon knopkasi bosilgalar sonini nolga tushurib qo'yadi agar
        knopka 2 sekund ichida 5 marta bosilmasa
        Bu funksiya onsettings_click funksiyasi ichida chaqiriladi
        """

        self.settings_click_count = 0
    #==============
    def build_other_settings(self):
        container = ctk.CTkFrame(self.other_window, fg_color=self.ADMIN_BG_COLOR)
        container.pack(fill="both", expand=True, padx=0, pady=0)

#--------------------------- Water- B1 -------------------------------
        water_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=350, fg_color=self.FRAME_BG_COLOR)
        water_frame.place(x=20, y=20)
        water_frame.pack_propagate(False)
        water_lbl = ctk.CTkLabel(water_frame, text="Water-B1", font=("Arial", 18, "bold"), text_color=self.TITLE_TEXT_COLOR)
        water_lbl.place(x=200, y=20)

        # water text
        water_txt_lbl = ctk.CTkLabel(water_frame, text="Text", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        water_txt_entry = ctk.CTkEntry(water_frame, placeholder_text="", width=450)

        # water price
        water_price_lbl = ctk.CTkLabel(water_frame, text="Price", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        water_price_entry = ctk.CTkEntry(water_frame, placeholder_text="", width=450)

        water_relay = ctk.CTkCheckBox(water_frame, text="Relay on / off")

        water_inverter_lbl = ctk.CTkLabel(water_frame, text="Inverter (0-100)", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        water_inverter_entry = ctk.CTkEntry(water_frame, placeholder_text="", width=450)

        water_save_button = ctk.CTkButton(water_frame, text="Save")

        water_txt_lbl.place(x=20, y=50)
        water_txt_entry.place(x=20, y=80)
        water_price_lbl.place(x=20, y=110)
        water_price_entry.place(x=20, y=140)
        water_relay.place(x=20, y=170)
        water_inverter_lbl.place(x=20, y=200)
        water_inverter_entry.place(x=20, y=230)
        water_save_button.place(x=200, y=270)
# ==================================================

# --------------------------- Pena- B2 -------------------------------
        pena_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450, fg_color=self.FRAME_BG_COLOR)
        pena_frame.place(x=540, y=20)
        pena_frame.pack_propagate(False)
        pena_lbl = ctk.CTkLabel(pena_frame, text="Pena-B2", font=("Arial", 18, "bold"),
                                 text_color=self.TITLE_TEXT_COLOR)
        pena_lbl.place(x=200, y=20)

        # water text
        pena_txt_lbl = ctk.CTkLabel(pena_frame, text="Text", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        pena_txt_entry = ctk.CTkEntry(pena_frame, placeholder_text="", width=450)

        # water price
        pena_price_lbl = ctk.CTkLabel(pena_frame, text="Price", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        pena_price_entry = ctk.CTkEntry(pena_frame, placeholder_text="", width=450)

        pena_highPuls_lbl = ctk.CTkLabel(pena_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                      text_color=self.LABEL_TEXT_COLOR)
        pena_highPuls_entry = ctk.CTkEntry(pena_frame, placeholder_text="", width=450)

        pena_lowPuls_lbl = ctk.CTkLabel(pena_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        pena_lowPuls_entry = ctk.CTkEntry(pena_frame, placeholder_text="", width=450)

        pena_relay = ctk.CTkCheckBox(pena_frame, text="PulsMode")

        pena_inverter_lbl = ctk.CTkLabel(pena_frame, text="Inverter (0-100)", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        pena_inverter_entry = ctk.CTkEntry(pena_frame, placeholder_text="", width=450)

        pena_save_button = ctk.CTkButton(pena_frame, text="Save")

        pena_txt_lbl.place(x=20, y=50)
        pena_txt_entry.place(x=20, y=80)
        pena_price_lbl.place(x=20, y=110)
        pena_price_entry.place(x=20, y=140)
        pena_highPuls_lbl.place(x=20, y=170)
        pena_highPuls_entry.place(x=20, y=200)
        pena_lowPuls_lbl.place(x=20, y=230)
        pena_lowPuls_entry.place(x=20, y=260)
        pena_relay.place(x=20, y=290)
        pena_inverter_lbl.place(x=20, y=320)
        pena_inverter_entry.place(x=20, y=350)
        pena_save_button.place(x=200, y=390)

# ==================================================

# --------------------------- Vosk- B3 -------------------------------
        vosk_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450, fg_color=self.FRAME_BG_COLOR)
        vosk_frame.place(x=20, y=400)
        vosk_frame.pack_propagate(False)
        vosk_lbl = ctk.CTkLabel(vosk_frame, text="Vosk-B3", font=("Arial", 18, "bold"),
                                 text_color=self.TITLE_TEXT_COLOR)
        vosk_lbl.place(x=200, y=20)

        # water text
        vosk_txt_lbl = ctk.CTkLabel(vosk_frame, text="Text", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        vosk_txt_entry = ctk.CTkEntry(vosk_frame, placeholder_text="", width=450)

        # water price
        vosk_price_lbl = ctk.CTkLabel(vosk_frame, text="Price", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        vosk_price_entry = ctk.CTkEntry(vosk_frame, placeholder_text="", width=450)

        vosk_highPuls_lbl = ctk.CTkLabel(vosk_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                      text_color=self.LABEL_TEXT_COLOR)
        vosk_highPuls_entry = ctk.CTkEntry(vosk_frame, placeholder_text="", width=450)

        vosk_lowPuls_lbl = ctk.CTkLabel(vosk_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        vosk_lowPuls_entry = ctk.CTkEntry(vosk_frame, placeholder_text="", width=450)

        vosk_relay = ctk.CTkCheckBox(vosk_frame, text="PulsMode")

        vosk_inverter_lbl = ctk.CTkLabel(vosk_frame, text="Inverter (0-100)", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        vosk_inverter_entry = ctk.CTkEntry(vosk_frame, placeholder_text="", width=450)

        vosk_save_button = ctk.CTkButton(vosk_frame, text="Save")

        vosk_txt_lbl.place(x=20, y=50)
        vosk_txt_entry.place(x=20, y=80)
        vosk_price_lbl.place(x=20, y=110)
        vosk_price_entry.place(x=20, y=140)
        vosk_highPuls_lbl.place(x=20, y=170)
        vosk_highPuls_entry.place(x=20, y=200)
        vosk_lowPuls_lbl.place(x=20, y=230)
        vosk_lowPuls_entry.place(x=20, y=260)
        vosk_relay.place(x=20, y=290)
        vosk_inverter_lbl.place(x=20, y=320)
        vosk_inverter_entry.place(x=20, y=350)
        vosk_save_button.place(x=200, y=390)

# ==================================================

# --------------------------- Nano- B4 -------------------------------
        nano_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450, fg_color=self.FRAME_BG_COLOR)
        nano_frame.place(x=540, y=500)
        nano_frame.pack_propagate(False)
        nano_lbl = ctk.CTkLabel(nano_frame, text="Nano-B4", font=("Arial", 18, "bold"),
                                 text_color=self.TITLE_TEXT_COLOR)
        nano_lbl.place(x=200, y=20)

        # water text
        nano_txt_lbl = ctk.CTkLabel(nano_frame, text="Text", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        nano_txt_entry = ctk.CTkEntry(nano_frame, placeholder_text="", width=450)

        # water price
        nano_price_lbl = ctk.CTkLabel(nano_frame, text="Price", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        nano_price_entry = ctk.CTkEntry(nano_frame, placeholder_text="", width=450)

        nano_highPuls_lbl = ctk.CTkLabel(nano_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                      text_color=self.LABEL_TEXT_COLOR)
        nano_highPuls_entry = ctk.CTkEntry(nano_frame, placeholder_text="", width=450)

        nano_lowPuls_lbl = ctk.CTkLabel(nano_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        nano_lowPuls_entry = ctk.CTkEntry(nano_frame, placeholder_text="", width=450)

        nano_relay = ctk.CTkCheckBox(nano_frame, text="PulsMode")

        nano_inverter_lbl = ctk.CTkLabel(nano_frame, text="Inverter (0-100)", font=("Arial", 14, "bold"), text_color=self.LABEL_TEXT_COLOR)
        nano_inverter_entry = ctk.CTkEntry(nano_frame, placeholder_text="", width=450)

        nano_save_button = ctk.CTkButton(nano_frame, text="Save")

        nano_txt_lbl.place(x=20, y=50)
        nano_txt_entry.place(x=20, y=80)
        nano_price_lbl.place(x=20, y=110)
        nano_price_entry.place(x=20, y=140)
        nano_highPuls_lbl.place(x=20, y=170)
        nano_highPuls_entry.place(x=20, y=200)
        nano_lowPuls_lbl.place(x=20, y=230)
        nano_lowPuls_entry.place(x=20, y=260)
        nano_relay.place(x=20, y=290)
        nano_inverter_lbl.place(x=20, y=320)
        nano_inverter_entry.place(x=20, y=350)
        nano_save_button.place(x=200, y=390)

# ==================================================

# --------------------------- Aktiv_ximiya- B5 -------------------------------
        aktiv_ximiya_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450, fg_color=self.FRAME_BG_COLOR)
        aktiv_ximiya_frame.place(x=20, y=880)
        aktiv_ximiya_frame.pack_propagate(False)
        aktiv_ximiya_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="Aktiv Ximiya-B5", font=("Arial", 18, "bold"),
                                text_color=self.TITLE_TEXT_COLOR)
        aktiv_ximiya_lbl.place(x=200, y=20)

        # water text
        aktiv_ximiya_txt_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="Text", font=("Arial", 14, "bold"),
                                    text_color=self.LABEL_TEXT_COLOR)
        aktiv_ximiya_txt_entry = ctk.CTkEntry(aktiv_ximiya_frame, placeholder_text="", width=450)

        # water price
        aktiv_ximiya_price_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="Price", font=("Arial", 14, "bold"),
                                      text_color=self.LABEL_TEXT_COLOR)
        aktiv_ximiya_price_entry = ctk.CTkEntry(aktiv_ximiya_frame, placeholder_text="", width=450)

        aktiv_ximiya_highPuls_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        aktiv_ximiya_highPuls_entry = ctk.CTkEntry(aktiv_ximiya_frame, placeholder_text="", width=450)

        aktiv_ximiya_lowPuls_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                        text_color=self.LABEL_TEXT_COLOR)
        aktiv_ximiya_lowPuls_entry = ctk.CTkEntry(aktiv_ximiya_frame, placeholder_text="", width=450)

        aktiv_ximiya_relay = ctk.CTkCheckBox(aktiv_ximiya_frame, text="PulsMode")

        aktiv_ximiya_inverter_lbl = ctk.CTkLabel(aktiv_ximiya_frame, text="Inverter (0-100)", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        aktiv_ximiya_inverter_entry = ctk.CTkEntry(aktiv_ximiya_frame, placeholder_text="", width=450)

        aktiv_ximiya_save_button = ctk.CTkButton(aktiv_ximiya_frame, text="Save")

        aktiv_ximiya_txt_lbl.place(x=20, y=50)
        aktiv_ximiya_txt_entry.place(x=20, y=80)
        aktiv_ximiya_price_lbl.place(x=20, y=110)
        aktiv_ximiya_price_entry.place(x=20, y=140)
        aktiv_ximiya_highPuls_lbl.place(x=20, y=170)
        aktiv_ximiya_highPuls_entry.place(x=20, y=200)
        aktiv_ximiya_lowPuls_lbl.place(x=20, y=230)
        aktiv_ximiya_lowPuls_entry.place(x=20, y=260)
        aktiv_ximiya_relay.place(x=20, y=290)
        aktiv_ximiya_inverter_lbl.place(x=20, y=320)
        aktiv_ximiya_inverter_entry.place(x=20, y=350)
        aktiv_ximiya_save_button.place(x=200, y=390)
        
# ==================================================

# --------------------------- Osmos- B6 -------------------------------
        osmos_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450,
                                          fg_color=self.FRAME_BG_COLOR)
        osmos_frame.place(x=540, y=980)
        osmos_frame.pack_propagate(False)
        osmos_lbl = ctk.CTkLabel(osmos_frame, text="Osmos-B6", font=("Arial", 18, "bold"),
                                        text_color=self.TITLE_TEXT_COLOR)
        osmos_lbl.place(x=200, y=20)

        # water text
        osmos_txt_lbl = ctk.CTkLabel(osmos_frame, text="Text", font=("Arial", 14, "bold"),
                                            text_color=self.LABEL_TEXT_COLOR)
        osmos_txt_entry = ctk.CTkEntry(osmos_frame, placeholder_text="", width=450)

        # water price
        osmos_price_lbl = ctk.CTkLabel(osmos_frame, text="Price", font=("Arial", 14, "bold"),
                                              text_color=self.LABEL_TEXT_COLOR)
        osmos_price_entry = ctk.CTkEntry(osmos_frame, placeholder_text="", width=450)

        osmos_highPuls_lbl = ctk.CTkLabel(osmos_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                                 text_color=self.LABEL_TEXT_COLOR)
        osmos_highPuls_entry = ctk.CTkEntry(osmos_frame, placeholder_text="", width=450)

        osmos_lowPuls_lbl = ctk.CTkLabel(osmos_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                                text_color=self.LABEL_TEXT_COLOR)
        osmos_lowPuls_entry = ctk.CTkEntry(osmos_frame, placeholder_text="", width=450)

        osmos_relay = ctk.CTkCheckBox(osmos_frame, text="PulsMode")

        osmos_inverter_lbl = ctk.CTkLabel(osmos_frame, text="Inverter (0-100)",
                                                 font=("Arial", 14, "bold"),
                                                 text_color=self.LABEL_TEXT_COLOR)
        osmos_inverter_entry = ctk.CTkEntry(osmos_frame, placeholder_text="", width=450)

        osmos_save_button = ctk.CTkButton(osmos_frame, text="Save")

        osmos_txt_lbl.place(x=20, y=50)
        osmos_txt_entry.place(x=20, y=80)
        osmos_price_lbl.place(x=20, y=110)
        osmos_price_entry.place(x=20, y=140)
        osmos_highPuls_lbl.place(x=20, y=170)
        osmos_highPuls_entry.place(x=20, y=200)
        osmos_lowPuls_lbl.place(x=20, y=230)
        osmos_lowPuls_entry.place(x=20, y=260)
        osmos_relay.place(x=20, y=290)
        osmos_inverter_lbl.place(x=20, y=320)
        osmos_inverter_entry.place(x=20, y=350)
        osmos_save_button.place(x=200, y=390)
# ==================================================

# --------------------------- Magic- B6 -------------------------------
        magic_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=450,
                                   fg_color=self.FRAME_BG_COLOR)
        magic_frame.place(x=20, y=1360)
        magic_frame.pack_propagate(False)
        magic_lbl = ctk.CTkLabel(magic_frame, text="Magic-B6", font=("Arial", 18, "bold"),
                                 text_color=self.TITLE_TEXT_COLOR)
        magic_lbl.place(x=200, y=20)

        # water text
        magic_txt_lbl = ctk.CTkLabel(magic_frame, text="Text", font=("Arial", 14, "bold"),
                                     text_color=self.LABEL_TEXT_COLOR)
        magic_txt_entry = ctk.CTkEntry(magic_frame, placeholder_text="", width=450)

        # water price
        magic_price_lbl = ctk.CTkLabel(magic_frame, text="Price", font=("Arial", 14, "bold"),
                                       text_color=self.LABEL_TEXT_COLOR)
        magic_price_entry = ctk.CTkEntry(magic_frame, placeholder_text="", width=450)

        magic_highPuls_lbl = ctk.CTkLabel(magic_frame, text="HighPuls", font=("Arial", 14, "bold"),
                                          text_color=self.LABEL_TEXT_COLOR)
        magic_highPuls_entry = ctk.CTkEntry(magic_frame, placeholder_text="", width=450)

        magic_lowPuls_lbl = ctk.CTkLabel(magic_frame, text="LowPuls", font=("Arial", 14, "bold"),
                                         text_color=self.LABEL_TEXT_COLOR)
        magic_lowPuls_entry = ctk.CTkEntry(magic_frame, placeholder_text="", width=450)

        magic_relay = ctk.CTkCheckBox(magic_frame, text="PulsMode")

        magic_inverter_lbl = ctk.CTkLabel(magic_frame, text="Inverter (0-100)",
                                          font=("Arial", 14, "bold"),
                                          text_color=self.LABEL_TEXT_COLOR)
        magic_inverter_entry = ctk.CTkEntry(magic_frame, placeholder_text="", width=450)

        magic_save_button = ctk.CTkButton(magic_frame, text="Save")

        magic_txt_lbl.place(x=20, y=50)
        magic_txt_entry.place(x=20, y=80)
        magic_price_lbl.place(x=20, y=110)
        magic_price_entry.place(x=20, y=140)
        magic_highPuls_lbl.place(x=20, y=170)
        magic_highPuls_entry.place(x=20, y=200)
        magic_lowPuls_lbl.place(x=20, y=230)
        magic_lowPuls_entry.place(x=20, y=260)
        magic_relay.place(x=20, y=290)
        magic_inverter_lbl.place(x=20, y=320)
        magic_inverter_entry.place(x=20, y=350)
        magic_save_button.place(x=200, y=390)

# ==================================================



    # ------------------ Other settings window ---------------------------
    def open_other_settings(self):
        self.other_window = ctk.CTkToplevel(self.app)
        self.other_window.title("Other Settings")
        self.other_window.geometry("900x900")
        self.other_window.attributes("-fullscreen", True)
        self.other_window.attributes("-topmost", True)

        self.build_other_settings()
    #==============


