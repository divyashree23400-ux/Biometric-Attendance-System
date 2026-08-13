import customtkinter as ctk
from tkinter import messagebox


class SettingsPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.master = master
        self.pack(fill="both", expand=True)

        self.sidebar_color = "#1E293B"
        self.main_color = "#F5F7FA"
        self.blue = "#2563EB"

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            fg_color=self.sidebar_color,
            corner_radius=0
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="BIOMETRIC\nATTENDANCE",
            font=("Arial",30,"bold"),
            text_color="white"
        ).pack(pady=(40,10))

        ctk.CTkLabel(
            self.sidebar,
            text="Administrator Panel",
            font=("Arial",16),
            text_color="#CBD5E1"
        ).pack(pady=(0,40))

        menu = [
            "🏠 Dashboard",
            "👨‍🎓 Students",
            "📷 Attendance",
            "📄 Reports",
            "⚙ Settings"
        ]

        for item in menu:

            if item == "⚙ Settings":
                fg = self.blue
                hover = "#1D4ED8"
            else:
                fg = "#334155"
                hover = "#475569"

            ctk.CTkButton(
                self.sidebar,
                text=item,
                height=45,
                fg_color=fg,
                hover_color=hover,
                corner_radius=8
            ).pack(fill="x", padx=18, pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="Logout",
            fg_color="red",
            hover_color="darkred",
            height=45
        ).pack(side="bottom", fill="x", padx=18, pady=20)

        self.main = ctk.CTkFrame(
            self,
            fg_color=self.main_color,
            corner_radius=0
        )

        self.main.pack(side="right", fill="both", expand=True)

        header = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        header.pack(fill="x", padx=30, pady=25)

        ctk.CTkLabel(
            header,
            text="System Settings",
            font=("Arial",34,"bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Configure application settings",
            font=("Arial",18),
            text_color="#64748B"
        ).pack(anchor="w")

        self.body = ctk.CTkFrame(
            self.main,
            corner_radius=15
        )

        self.body.pack(fill="both", expand=True, padx=30, pady=20)

        self.create_settings()
    def create_settings(self):

        ctk.CTkLabel(
            self.body,
            text="Application Settings",
            font=("Arial",24,"bold")
        ).pack(pady=20)

        # Institute Name
        ctk.CTkLabel(
            self.body,
            text="Institute Name",
            font=("Arial",15,"bold")
        ).pack(anchor="w", padx=30)

        self.institute = ctk.CTkEntry(
            self.body,
            width=450,
            placeholder_text="Enter Institute Name"
        )
        self.institute.pack(pady=(5,15))

        # Firebase URL
        ctk.CTkLabel(
            self.body,
            text="Firebase URL",
            font=("Arial",15,"bold")
        ).pack(anchor="w", padx=30)

        self.firebase = ctk.CTkEntry(
            self.body,
            width=450,
            placeholder_text="Enter Firebase Database URL"
        )
        self.firebase.pack(pady=(5,15))

        # Camera ID
        ctk.CTkLabel(
            self.body,
            text="Camera ID",
            font=("Arial",15,"bold")
        ).pack(anchor="w", padx=30)

        self.camera = ctk.CTkEntry(
            self.body,
            width=450,
            placeholder_text="0"
        )
        self.camera.pack(pady=(5,15))

        # Attendance Time
        ctk.CTkLabel(
            self.body,
            text="Attendance Time",
            font=("Arial",15,"bold")
        ).pack(anchor="w", padx=30)

        self.time = ctk.CTkEntry(
            self.body,
            width=450,
            placeholder_text="09:00 AM"
        )
        self.time.pack(pady=(5,25))

        ctk.CTkButton(
            self.body,
            text="💾 Save Settings",
            width=250,
            height=45,
            fg_color=self.blue,
            hover_color="#1D4ED8",
            command=self.save_settings
        ).pack(pady=15)
    def save_settings(self):

        messagebox.showinfo(
            "Success",
            "Settings saved successfully!"
        )
        