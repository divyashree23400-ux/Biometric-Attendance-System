import customtkinter as ctk

# Import Pages
from pages.dashboard import Dashboard
from pages.students import StudentsPage
from pages.attendance import AttendancePage
from pages.reports import ReportsPage
from pages.settings import SettingsPage

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Biometric Attendance System")
        self.geometry("1600x900")
        self.minsize(1400, 800)

        # ==========================================
        # THE FIX: Create a Tabbed Navigation Menu
        # ==========================================
        self.tab_view = ctk.CTkTabview(self)
        self.tab_view.pack(fill="both", expand=True, padx=10, pady=10)

        # Create the individual tabs
        self.tab_view.add("Dashboard")
        self.tab_view.add("Students")
        self.tab_view.add("Attendance")
        self.tab_view.add("Reports")
        self.tab_view.add("Settings")

        # Load each page directly into its own tab!
        Dashboard(self.tab_view.tab("Dashboard"))
        StudentsPage(self.tab_view.tab("Students"))
        AttendancePage(self.tab_view.tab("Attendance"))
        ReportsPage(self.tab_view.tab("Reports"))
        SettingsPage(self.tab_view.tab("Settings"))


if __name__ == "__main__":
    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")

    app = App()
    app.mainloop()