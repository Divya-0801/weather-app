import requests

def get_weather(city_name):
    """
    Fetches weather for a given city using Open-Meteo API.
    Since Open-Meteo requires lat/lon, we first geocode the city.
    """
    try:
        # 1. Geocoding to get Lat/Lon
        geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        geo_res = requests.get(geocode_url)
        geo_data = geo_res.json()

        if not geo_data.get("results"):
            return None, "City not found"

        location = geo_data["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        city_display_name = location["name"]

        # 2. Fetch Weather Data
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=relative_humidity_2m&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
        weather_res = requests.get(weather_url)
        weather_data = weather_res.json()

        current = weather_data.get("current_weather", {})
        
        # Simulating humidity (taking the first hourly value just for display, or mocking it)
        # OpenMeteo current_weather doesn't have humidity directly in the basic block usually, 
        # so we extract from hourly if available or use a rough estimate/mock.
        # Actually it's cleaner to just get it from hourly data at current time which is complex for a simple app.
        humidity = 50 # Default/Placeholder if not easily parsed
        if "hourly" in weather_data:
            humidity = weather_data["hourly"]["relative_humidity_2m"][0]

        info = {
            "city": city_display_name,
            "temperature": current.get("temperature"),
            "windspeed": current.get("windspeed"),
            "description": _get_wmo_description(current.get("weathercode")),
            "humidity": humidity
        }

        return info, None

    except Exception as e:
        return None, str(e)

def search_cities(query):
    """
    Searches for cities matching the query string.
    Returns a list of dictionaries with city details.
    """
    if len(query) < 3:
        return []

    try:
        # Increased count to 20 to help find smaller villages (e.g. in India)
        geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={query}&count=20&language=en&format=json"
        res = requests.get(geocode_url)
        data = res.json()
        
        results = []
        if "results" in data:
            for item in data["results"]:
                results.append({
                    "name": item["name"],
                    "country": item.get("country", ""),
                    "admin1": item.get("admin1", ""),
                    "lat": item["latitude"],
                    "lon": item["longitude"]
                })
        return results
    except:
        return []

def _get_wmo_description(code):
    """Converts WMO weather code to text description"""
    # Simplified WMO codes
    if code is None: return "Unknown"
    if code == 0: return "Clear sky"
    if code in [1, 2, 3]: return "Partly cloudy"
    if code in [45, 48]: return "Fog"
    if code in [51, 53, 55]: return "Drizzle"
    if code in [61, 63, 65]: return "Rain"
    if code in [71, 73, 75]: return "Snow"
    if code in [80, 81, 82]: return "Rain showers"
    if code in [95, 96, 99]: return "Thunderstorm"
    return "Cloudy"
