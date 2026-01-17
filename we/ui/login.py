import customtkinter as ctk
from utils import auth

class LoginFrame(ctk.CTkFrame):
    def __init__(self, master, switch_callback):
        super().__init__(master, fg_color="transparent")
        self.switch_callback = switch_callback

        self.setup_ui()

    def setup_ui(self):
        # Center Content
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Main Card - Glass Effect Simulation (Dark semi-transparent look)
        # using a dark color that blends well with the night sky
        self.card = ctk.CTkFrame(self, corner_radius=25, fg_color="#1a1a2e", border_color="#4e3b75", border_width=2, width=400, height=520)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        self.label_title = ctk.CTkLabel(self.card, text="Welcome Back", font=("Segoe UI", 32, "bold"), text_color="white")
        self.label_title.place(relx=0.5, rely=0.15, anchor="center")
        
        sub_title = ctk.CTkLabel(self.card, text="Login to continue", font=("Segoe UI", 14), text_color="#a0a0c0")
        sub_title.place(relx=0.5, rely=0.22, anchor="center")

        # Username
        self.entry_user = ctk.CTkEntry(self.card, placeholder_text="Username", width=280, height=45, 
                                     corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_user.place(relx=0.5, rely=0.38, anchor="center")

        # Password
        self.entry_pass = ctk.CTkEntry(self.card, placeholder_text="Password", show="*", width=280, height=45,
                                     corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_pass.place(relx=0.5, rely=0.50, anchor="center")

        # Login Button
        self.btn_login = ctk.CTkButton(self.card, text="LOGIN", command=self.handle_login, width=280, height=45, 
                                     corner_radius=22, fg_color="#6c5ce7", hover_color="#5849be",
                                     font=("Segoe UI", 14, "bold"))
        self.btn_login.place(relx=0.5, rely=0.65, anchor="center")

        # Signup Link
        self.btn_signup = ctk.CTkButton(self.card, text="Create Account", command=lambda: self.switch_callback("signup"), 
                                      fg_color="transparent", text_color="#a29bfe", hover_color="#262640",
                                      font=("Segoe UI", 12))
        self.btn_signup.place(relx=0.5, rely=0.78, anchor="center")

        # Error Label
        self.lbl_error = ctk.CTkLabel(self.card, text="", text_color="#ff7675", font=("Segoe UI", 12))
        self.lbl_error.place(relx=0.5, rely=0.90, anchor="center")

    def handle_login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()

        if not username or not password:
            self.lbl_error.configure(text="Please fill all fields")
            return

        success, msg = auth.login(username, password)
        if success:
            self.lbl_error.configure(text=msg, text_color="#00b894")
            self.after(500, lambda: self.switch_callback("weather"))
        else:
            self.lbl_error.configure(text=msg, text_color="#ff7675")
