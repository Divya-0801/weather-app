import customtkinter as ctk
from utils import auth

class SignupFrame(ctk.CTkFrame):
    def __init__(self, master, switch_callback):
        super().__init__(master, fg_color="transparent")
        self.switch_callback = switch_callback

        self.setup_ui()

    def setup_ui(self):
        # Center Content
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Main Card
        self.card = ctk.CTkFrame(self, corner_radius=25, fg_color="#1a1a2e", border_color="#4e3b75", border_width=2, width=400, height=600)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        self.label_title = ctk.CTkLabel(self.card, text="Create Account", font=("Segoe UI", 32, "bold"), text_color="white")
        self.label_title.place(relx=0.5, rely=0.10, anchor="center")

        # Username
        self.entry_user = ctk.CTkEntry(self.card, placeholder_text="Username", width=280, height=45, 
                                     corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_user.place(relx=0.5, rely=0.25, anchor="center")

        # Email
        self.entry_email = ctk.CTkEntry(self.card, placeholder_text="Email", width=280, height=45,
                                      corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_email.place(relx=0.5, rely=0.38, anchor="center")

        # Password
        self.entry_pass = ctk.CTkEntry(self.card, placeholder_text="Password", show="*", width=280, height=45,
                                     corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_pass.place(relx=0.5, rely=0.51, anchor="center")

        # Confirm Password
        self.entry_confirm = ctk.CTkEntry(self.card, placeholder_text="Confirm Password", show="*", width=280, height=45,
                                        corner_radius=12, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_confirm.place(relx=0.5, rely=0.64, anchor="center")

        # Signup Button
        self.btn_signup = ctk.CTkButton(self.card, text="SIGN UP", command=self.handle_signup, width=280, height=45, 
                                      corner_radius=22, fg_color="#6c5ce7", hover_color="#5849be",
                                      font=("Segoe UI", 14, "bold"))
        self.btn_signup.place(relx=0.5, rely=0.78, anchor="center")

        # Back to Login
        self.btn_login = ctk.CTkButton(self.card, text="Back to Login", command=lambda: self.switch_callback("login"), 
                                     fg_color="transparent", text_color="#a29bfe", hover_color="#262640",
                                     font=("Segoe UI", 12))
        self.btn_login.place(relx=0.5, rely=0.88, anchor="center")

        # Error Label
        self.lbl_error = ctk.CTkLabel(self.card, text="", text_color="#ff7675", font=("Segoe UI", 12))
        self.lbl_error.place(relx=0.5, rely=0.95, anchor="center")

    def handle_signup(self):
        username = self.entry_user.get()
        email = self.entry_email.get()
        password = self.entry_pass.get()
        confirm = self.entry_confirm.get()

        if not username or not email or not password or not confirm:
            self.lbl_error.configure(text="Please fill all fields", text_color="#ff7675")
            return

        if password != confirm:
            self.lbl_error.configure(text="Passwords do not match", text_color="#ff7675")
            return

        success, msg = auth.signup(username, email, password)
        if success:
            self.lbl_error.configure(text=msg, text_color="#00b894")
            self.after(1000, lambda: self.switch_callback("login"))
        else:
            self.lbl_error.configure(text=msg, text_color="#ff7675")
