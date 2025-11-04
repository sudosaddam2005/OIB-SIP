from flask import Flask, request, jsonify
from flask_cors import CORS 
import requests

app = Flask(__name__)
CORS(app)

API_KEY = "USED --- YOUR ---- API ---- KEY--- FROM OPENAPI"
BASE_URL = "https://api.weatherapi.com/v1/current.json"

@app.route("/weather", methods=["GET"])
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "City name required"}), 400

    try:
        response = requests.get(f"{BASE_URL}?key={API_KEY}&q={city}")
        data = response.json()

        location = data["location"]
        current = data["current"]

        weather_info = {
            "city": location["name"],
            "region": location["region"],
            "country": location["country"],
            "lat": location["lat"],
            "lon": location["lon"],
            "local_time": location["localtime"],
            "temp_c": current["temp_c"],
            "wind_mph": current["wind_mph"],
            "wind_kph": current["wind_kph"],
            "humidity": current["humidity"],
            "cloud": current["cloud"],
            "uv_index": current["uv"],
        }

        return jsonify(weather_info)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(port=5000)
