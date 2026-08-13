import customtkinter as ctk
from tkinter import messagebox

class ReportsPage(ctk.CTkFrame):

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

            if item == "📄 Reports":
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
            text="Attendance Reports",
            font=("Arial",34,"bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Generate and export attendance reports",
            font=("Arial",18),
            text_color="#64748B"
        ).pack(anchor="w")

        container = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        container.pack(fill="both", expand=True, padx=25, pady=10)

        self.left = ctk.CTkFrame(
            container,
            width=350,
            corner_radius=15
        )

        self.left.pack(side="left", fill="y", padx=(0,20))
        self.left.pack_propagate(False)

        self.right = ctk.CTkFrame(
            container,
            corner_radius=15
        )

        self.right.pack(side="right", fill="both", expand=True)

        self.create_filters()
        self.create_report_table()
    def create_filters(self):

        ctk.CTkLabel(
            self.left,
            text="Report Filters",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        # From Date
        ctk.CTkLabel(
            self.left,
            text="From Date",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25)

        self.from_date = ctk.CTkEntry(
            self.left,
            width=280,
            placeholder_text="DD-MM-YYYY"
        )
        self.from_date.pack(pady=(5, 15))

        # To Date
        ctk.CTkLabel(
            self.left,
            text="To Date",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25)

        self.to_date = ctk.CTkEntry(
            self.left,
            width=280,
            placeholder_text="DD-MM-YYYY"
        )
        self.to_date.pack(pady=(5, 15))

        # Roll Number
        ctk.CTkLabel(
            self.left,
            text="Student Roll Number",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25)

        self.roll = ctk.CTkEntry(
            self.left,
            width=280,
            placeholder_text="Enter Roll Number"
        )
        self.roll.pack(pady=(5, 15))

        # Report Type
        ctk.CTkLabel(
            self.left,
            text="Report Type",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25)

        self.report_type = ctk.CTkComboBox(
            self.left,
            values=[
                "Daily",
                "Weekly",
                "Monthly"
            ],
            width=280
        )
        self.report_type.pack(pady=(5, 20))

        # Buttons
        ctk.CTkButton(
            self.left,
            text="📊 Generate Report",
            width=280,
            height=45,
            fg_color=self.blue,
            hover_color="#1D4ED8",
            command=self.generate_report
        ).pack(pady=10)

        ctk.CTkButton(
            self.left,
            text="📥 Export CSV",
            width=280,
            height=45,
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.export_report
        ).pack(pady=10)
    def create_report_table(self):

        ctk.CTkLabel(
            self.right,
            text="Generated Reports",
            font=("Arial", 24, "bold")
        ).pack(pady=(20, 10))

        # Table Header
        header = ctk.CTkFrame(
            self.right,
            corner_radius=10
        )
        header.pack(fill="x", padx=20)

        headings = [
            "Roll No",
            "Student Name",
            "Date",
            "Time",
            "Status"
        ]

        for heading in headings:
            ctk.CTkLabel(
                header,
                text=heading,
                width=135,
                font=("Arial", 15, "bold")
            ).pack(side="left", pady=10)

        # Scrollable Table
        self.report_body = ctk.CTkScrollableFrame(
            self.right,
            height=500
        )
        self.report_body.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        sample_data = [
            ("101","Krishna","15-05-2026","09:00 AM","Present"),
            ("102","Rahul Sharma","15-05-2026","09:03 AM","Present"),
            ("103","Anjali Patel","15-05-2026","09:05 AM","Late"),
            ("104","Amit Kumar","15-05-2026","09:01 AM","Present"),
            ("105","Priya Verma","15-05-2026","09:08 AM","Absent")
        ]

        for roll, name, date, time, status in sample_data:

            row = ctk.CTkFrame(self.report_body)
            row.pack(fill="x", pady=5)

            ctk.CTkLabel(row, text=roll, width=135).pack(side="left")
            ctk.CTkLabel(row, text=name, width=135).pack(side="left")
            ctk.CTkLabel(row, text=date, width=135).pack(side="left")
            ctk.CTkLabel(row, text=time, width=135).pack(side="left")

            if status == "Present":
                color = "#16A34A"
            elif status == "Late":
                color = "#F59E0B"
            else:
                color = "#DC2626"

            ctk.CTkLabel(
                row,
                text=status,
                width=135,
                text_color=color,
                font=("Arial", 14, "bold")
            ).pack(side="left")
    def generate_report(self):

        messagebox.showinfo(
            "Report",
            "Report generated successfully!"
        )


    def export_report(self):

        messagebox.showinfo(
            "Export",
            "Report exported successfully!"
        )