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
        mba_frame = ctk.CTkFrame(container, corner_radius=20, width=500, height=300, fg_color=self.FRAME_BG_COLOR)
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



#==================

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
