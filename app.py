from flask import Flask, request, render_template
import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app=Flask(__name__)

API_KEY=os.getenv("OPENWEATHER_API_KEY")

@app.route('/',methods=["GET","POST"])
def index():
    current_datetime1 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if request.method=="POST":
        city=request.form["city"].strip()
        weather,error=get_weather(city)
        
        if error:
            return render_template("home.html", error=error, current_datetime1=current_datetime1)
        return render_template("home.html", weather=weather, current_datetime1=current_datetime1)
    return render_template("home.html")

       
def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url, timeout=5)
    data = response.json()

    if data.get("cod") != 200:
        message = data.get("message", "City not found.")
        return None, f"{city}: {message}"

    weather = {
        "city": data.get("name", city),
        "longitude": data["coord"]["lon"],
        "latitude": data["coord"]["lat"],
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "temp_min": data["main"]["temp_min"],
        "temp_max": data["main"]["temp_max"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "precipitation": data.get("rain", {}).get("1h", 0),
        "description": data["weather"][0]["description"].title(),
        "country": data["sys"]["country"]
    }

    return weather, None
      
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)