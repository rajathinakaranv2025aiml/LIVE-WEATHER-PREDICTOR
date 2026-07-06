from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

API_KEY = "d32126c5465d7168a5109d0276874822"

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/weather')
def get_weather():
    lat = request.args.get('lat')
    lon = request.args.get('lon')

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        data_json = response.json()

        if response.status_code != 200:
            return jsonify({
                "error": data_json.get("message", "API error")
            }), response.status_code

        # ✅ Enhanced response
        data = {
            "temp": round(data_json["main"]["temp"], 1),
            "feels_like": round(data_json["main"]["feels_like"], 1),
            "humidity": data_json["main"]["humidity"],
            "description": data_json["weather"][0]["description"],
            "icon": data_json["weather"][0]["icon"],
            "city": data_json["name"],
            "wind": data_json["wind"]["speed"]
        }

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True) 