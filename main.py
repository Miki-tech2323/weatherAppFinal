import datetime as dt
import requests
from PIL import Image, ImageTk
import tkinter as tk 
from pathlib import Path
import os
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / "key.env"
load_dotenv(dotenv_path=env_path)

base_url = "https://api.openweathermap.org/data/2.5/weather"
api_key = os.getenv("MY_API_KEY")


def api_request():
    city = entry.get().strip()
    if not city:
        status_label.config(text="Please enter a city name.")
        return

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]

        
        temp_label.config(text=f"Temperature: {temp}°C")
        max_temp_label.config(text=f"Max temperature: {temp_max}°C")
        min_temp_label.config(text=f"Min temperature: {temp_min}°C")
        feelslike_label.config(text=f"Feels like: {feels_like}")

        weather_condition = data["weather"][0]["main"]
        print(weather_condition)

        match weather_condition:
            case "Clouds":
                weather_label.config(text="Weather: Clouds")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resouces" / "cloudy.png"

                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)

                image_label.config(image=tk_image)
                image_label.image = tk_image
            case "Drizzle":
                weather_label.config(text="Weather: Drizzle")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resources" / "drizzle.png"
                
                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)
                
                image_label.config(image=tk_image)
                image_label.image = tk_image
            case "Thunderstorm":
                    weather_label.config(text="Weather: Thunderstorm")
                    script_dir = Path(__file__).resolve().parent
                    image_path = script_dir / "resouces" / "thunderstorm.png"

                    image = Image.open(image_path)
                    image = image.resize((175, 100))  
                    tk_image = ImageTk.PhotoImage(image)

                    image_label.config(image=tk_image)
                    image_label.image = tk_image
            case "Rain":
                weather_label.config(text="Weather: Rain")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resouces" / "rain.png"

                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)

                image_label.config(image=tk_image)
                image_label.image = tk_image
            case "Snow":
                weather_label.config(text="Weather: Snow")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resouces" / "snow.png"

                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)

                image_label.config(image=tk_image)
                image_label.image = tk_image
            case "Mist":
                weather_label.config(text="Weather: Mist")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resouces" / "mist.png"

                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)

                image_label.config(image=tk_image)
                image_label.image = tk_image
            case "Clear":
                weather_label.config(text="Weather: Clear")
                script_dir = Path(__file__).resolve().parent
                image_path = script_dir / "resouces" / "clear.png"

                image = Image.open(image_path)
                image = image.resize((175, 100))  
                tk_image = ImageTk.PhotoImage(image)

                image_label.config(image=tk_image)
                image_label.image = tk_image
    else:
        error_msg = data.get("message", "Could not fetch weather")
        status_label.config(text=f"Error: {error_msg}")


window = tk.Tk()
window.geometry("600x300")

h1_label = tk.Label(window, text="Weather App", font=("Arial", 14, "bold"))
h1_label.place(x=185, y=10)

h2_label = tk.Label(window, text="City:")
h2_label.place(x=165, y=42)

entry = tk.Entry(window, width=14, font=("Arial", 12))
entry.place(x=200, y=40)

enter_btn = tk.Button(window, text="Get Weather", command=api_request)
enter_btn.place(x=200, y=72)

status_label = tk.Label(window, text="")
status_label.place(x=150, y=110)

temp_label = tk.Label(window, text="Temperature: --")
temp_label.place(x=20, y=135)

max_temp_label = tk.Label(window, text="Max temperature: --")
max_temp_label.place(x=20, y=160)

min_temp_label = tk.Label(window, text="Min temperature: --")
min_temp_label.place(x=20, y=185)

feelslike_label = tk.Label(window, text="Feels like: --")
feelslike_label.place(x=20, y=210)

weather_label = tk.Label(window, text="Weather: --")
weather_label.place(x=205, y=135)

image_label = tk.Label(window)
image_label.place(x=205, y= 160)

window.mainloop()