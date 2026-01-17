import customtkinter as ctk
from PIL import Image, ImageTk
import os
from ui.login import LoginFrame
from ui.signup import SignupFrame
from ui.weather import WeatherFrame

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Antigravity Weather App")
        self.geometry("1000x700")
        self.resizable(False, False)
        
        # Configure layout logic
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Load Background Image
        current_dir = os.path.dirname(os.path.abspath(__file__))
        bg_path = os.path.join(current_dir, "assets", "background.png")
        
        try:
            # Open and resize image to fit window (fixed size for simplicity)
            self.bg_image = ctk.CTkImage(Image.open(bg_path), size=(1000, 700))
            self.bg_label = ctk.CTkLabel(self, text="", image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading background: {e}")

        self.current_frame = None
        self.frames = {}

        # Initialize Frames - transparent fg_color to show background
        self.frames["login"] = LoginFrame(self, self.switch_frame)
        self.frames["signup"] = SignupFrame(self, self.switch_frame)
        self.frames["weather"] = WeatherFrame(self, self.switch_frame)

        # Start with Login
        self.switch_frame("login")

    def switch_frame(self, frame_name):
        new_frame = self.frames.get(frame_name)
        
        if self.current_frame:
            self.current_frame.grid_forget()

        if new_frame:
            new_frame.grid(row=0, column=0, sticky="nsew")
            self.current_frame = new_frame
            # Lift frame above background
            new_frame.lift()
        else:
            print(f"Frame {frame_name} not found.")

if __name__ == "__main__":
    app = App()
    app.mainloop()
