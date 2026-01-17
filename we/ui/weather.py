import customtkinter as ctk
from utils import weather_api
from PIL import Image, ImageTk
import threading
import time

class WeatherFrame(ctk.CTkFrame):
    def __init__(self, master, switch_callback):
        super().__init__(master, fg_color="transparent")
        self.switch_callback = switch_callback
        self.search_timer = None

        self.setup_ui()

    def setup_ui(self):
        # Center Content
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Main Card (Glassy)
        self.card = ctk.CTkFrame(self, corner_radius=25, fg_color="#1a1a2e", border_color="#4e3b75", border_width=2, width=800, height=600)
        self.card.place(relx=0.5, rely=0.5, anchor="center")

        # --- Top Section: Search & Logout ---
        self.top_frame = ctk.CTkFrame(self.card, fg_color="transparent", height=50)
        self.top_frame.place(relx=0.5, rely=0.08, relwidth=0.9, anchor="center")
        
        # Search Entry with Key binding
        self.entry_city = ctk.CTkEntry(self.top_frame, placeholder_text="Search City...", width=250, height=35,
                                     corner_radius=15, border_color="#4e3b75", fg_color="#262640", text_color="white")
        self.entry_city.pack(side="left", padx=10)
        self.entry_city.bind("<KeyRelease>", self.on_search_type)
        
        self.btn_search = ctk.CTkButton(self.top_frame, text="Search", command=self.search_weather, width=80, height=35,
                                      corner_radius=15, fg_color="#6c5ce7", hover_color="#5849be")
        self.btn_search.pack(side="left")

        self.btn_logout = ctk.CTkButton(self.top_frame, text="Logout", command=self.handle_logout, width=80, height=35,
                                      corner_radius=15, fg_color="#d63031", hover_color="#b71c1c")
        self.btn_logout.pack(side="right")
        
        # Suggestion Box (Hidden initially) - Increased height for more results
        self.suggestion_frame = ctk.CTkScrollableFrame(self.card, width=250, height=250, corner_radius=10, 
                                                       fg_color="#262640", border_color="#4e3b75", border_width=1)
        self.suggestion_frame.place(x=70, y=75) # Absolute positioning relative to card (approximate)
        self.suggestion_frame.place_forget()

        # --- Main Info (Left Side) ---
        self.main_info = ctk.CTkFrame(self.card, fg_color="transparent")
        self.main_info.place(relx=0.25, rely=0.35, relwidth=0.4, relheight=0.4, anchor="center")
        
        self.lbl_temp = ctk.CTkLabel(self.main_info, text="--°", font=("Segoe UI", 96, "bold"), text_color="white")
        self.lbl_temp.pack()
        
        self.lbl_city = ctk.CTkLabel(self.main_info, text="City Name", font=("Segoe UI", 24), text_color="#a29bfe")
        self.lbl_city.pack()
        
        self.lbl_desc = ctk.CTkLabel(self.main_info, text="Condition", font=("Segoe UI", 18), text_color="#dfe6e9")
        self.lbl_desc.pack(pady=5)

        # --- Details Cards (Right Side) ---
        self.details_frame = ctk.CTkFrame(self.card, fg_color="transparent")
        self.details_frame.place(relx=0.75, rely=0.35, relwidth=0.4, relheight=0.4, anchor="center")

        # Grid for details
        self.details_frame.columnconfigure((0,1), weight=1)
        self.details_frame.rowconfigure((0,1), weight=1)
        
        self._create_detail_card("Humidity", "--%", 0, 0)
        self._create_detail_card("Wind", "-- km/h", 0, 1)
        self._create_detail_card("Precip", "0%", 1, 0)
        self._create_detail_card("Pressure", "1013 hPa", 1, 1)

        # --- Bottom Forecast (Mock) ---
        self.forecast_frame = ctk.CTkFrame(self.card, fg_color="#262640", corner_radius=15, height=150)
        self.forecast_frame.place(relx=0.5, rely=0.75, relwidth=0.9, anchor="center")
        
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, day in enumerate(days):
            frame = ctk.CTkFrame(self.forecast_frame, fg_color="transparent")
            frame.pack(side="left", expand=True, fill="y", padx=5, pady=5)
            
            ctk.CTkLabel(frame, text=day, font=("Segoe UI", 12, "bold"), text_color="#a0a0c0").pack()
            # Placeholder icon
            ctk.CTkLabel(frame, text="☀", font=("Segoe UI", 20), text_color="#fdcb6e").pack(pady=5)
            ctk.CTkLabel(frame, text=f"{20+i}°", font=("Segoe UI", 14), text_color="white").pack()

        self.lbl_error = ctk.CTkLabel(self.card, text="", text_color="#ff7675", font=("Segoe UI", 12))
        self.lbl_error.place(relx=0.5, rely=0.95, anchor="center")
        
        # Position adjustments for suggestions
        # Need to update placement after idle to get correct coordinates if dynamic, 
        # but fixed relative to card is safer for now.
        # Card center is 0.5, 0.5. Top frame is 0.08. 
        # Entry is left packed. 
        # Calculating exact position for suggestion frame is tricky in relative layouts.
        # We will anchor it to the top-left of the card with an offset.
        self.suggestion_frame.place(relx=0.06, rely=0.14, anchor="nw")
        self.suggestion_frame.place_forget()


    def _create_detail_card(self, title, value, row, col):
        card = ctk.CTkFrame(self.details_frame, fg_color="#262640", corner_radius=15)
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(card, text=title, font=("Segoe UI", 12), text_color="#a0a0c0").pack(pady=(15, 0))
        lbl_val = ctk.CTkLabel(card, text=value, font=("Segoe UI", 18, "bold"), text_color="white")
        lbl_val.pack(pady=5)
        
        if title == "Humidity": self.lbl_humidity_val = lbl_val
        if title == "Wind": self.lbl_wind_val = lbl_val

    def on_search_type(self, event):
        query = self.entry_city.get()
        if self.search_timer:
            self.after_cancel(self.search_timer)
        
        if len(query) >= 3:
            self.search_timer = self.after(500, lambda: self._fetch_suggestions(query))
        else:
            self.suggestion_frame.place_forget()

    def _fetch_suggestions(self, query):
        threading.Thread(target=self._run_suggestion_search, args=(query,), daemon=True).start()

    def _run_suggestion_search(self, query):
        results = weather_api.search_cities(query)
        self.after(0, lambda: self._update_suggestions(results))

    def _update_suggestions(self, results):
        # Clear existing
        for widget in self.suggestion_frame.winfo_children():
            widget.destroy()
            
        if not results:
            self.suggestion_frame.place_forget()
            return

        for city in results:
            name = f"{city['name']}, {city['country']}"
            if city['admin1']:
                name += f" ({city['admin1']})"
            
            btn = ctk.CTkButton(self.suggestion_frame, text=name, anchor="w", fg_color="transparent", 
                                text_color="white", hover_color="#6c5ce7",
                                command=lambda c=city['name']: self.select_city(c))
            btn.pack(fill="x", pady=2)
            
        self.suggestion_frame.lift() # Ensure on top
        self.suggestion_frame.place(relx=0.06, rely=0.14, anchor="nw")

    def select_city(self, city_name):
        self.entry_city.delete(0, 'end')
        self.entry_city.insert(0, city_name)
        self.suggestion_frame.place_forget()
        self.search_weather()

    def search_weather(self):
        city = self.entry_city.get()
        self.suggestion_frame.place_forget()
        if not city:
            return

        self.lbl_error.configure(text="Fetching...", text_color="gray")
        threading.Thread(target=self._fetch_weather_thread, args=(city,), daemon=True).start()

    def _fetch_weather_thread(self, city):
        data, error = weather_api.get_weather(city)
        self.after(0, lambda: self._update_ui(data, error))

    def _update_ui(self, data, error):
        if error:
            self.lbl_error.configure(text=error, text_color="#ff7675")
        else:
            self.lbl_error.configure(text="")
            self.lbl_city.configure(text=data["city"])
            self.lbl_temp.configure(text=f"{int(data['temperature'])}°")
            self.lbl_desc.configure(text=data["description"])
            self.lbl_humidity_val.configure(text=f"{data['humidity']}%")
            self.lbl_wind_val.configure(text=f"{data['windspeed']} km/h")

    def handle_logout(self):
        self.suggestion_frame.place_forget()
        self.switch_callback("login")
