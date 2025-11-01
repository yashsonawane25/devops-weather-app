# DevOps Weather App - Flask server
# NOTE: Replace 'YOUR_OPENWEATHER_API_KEY' with your actual API key from OpenWeather (https://openweathermap.org/).
from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    error = None
    if request.method == 'POST':
        city = request.form.get('city', '').strip()
        api_key = os.environ.get('OPENWEATHER_API_KEY', 'YOUR_OPENWEATHER_API_KEY')
        if not city:
            error = "Please enter a city name."
        else:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    weather_data = response.json()
                else:
                    error = f"Error: received status {response.status_code} from API."
            except Exception as e:
                error = str(e)
    return render_template('index.html', weather=weather_data, error=error)

if __name__ == '__main__':
    # Run the Flask app on host 0.0.0.0 so it is reachable from Docker
    app.run(host='0.0.0.0', port=5000, debug=True)
