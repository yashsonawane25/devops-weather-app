# DevOps Weather App (Devops-weather-app)

This is a small Flask application used to practice CI/CD with Jenkins, Docker, and basic automated testing with pytest.

## Project Structure
- `app.py` - Flask web application
- `templates/index.html` - Simple HTML page
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container build instructions
- `Jenkinsfile` - Example Jenkins declarative pipeline (configured for your GitHub repo)
- `test_app.py` - Basic pytest tests

## Quick Start (Localhost + Docker)
1. Clone the repository (or extract this project):
   ```bash
   git clone https://github.com/yashsonawane25/devops-weather-app.git
   cd devops-weather-app
   ```
2. (Optional) Create a Python virtual environment and install deps:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Set your OpenWeather API key as environment variable:
   ```bash
   export OPENWEATHER_API_KEY=your_real_api_key_here
   ```
4. Build & run with Docker (recommended):
   ```bash
   docker build -t devops-weather-app .
   docker run -d -p 5000:5000 -e OPENWEATHER_API_KEY=$OPENWEATHER_API_KEY devops-weather-app
   ```
   Then open http://localhost:5000 in your browser.

## Jenkins Usage (Local Jenkins host)
- The Jenkinsfile included is configured to clone from your GitHub repo `yashsonawane25/devops-weather-app`.
- For local testing, make sure Jenkins can run Docker commands (Jenkins user must have docker access).
- It's recommended to store your OpenWeather API key in Jenkins Credentials and reference it in the pipeline.

## Run tests locally
```bash
pytest -q
```

## Notes
- Replace the placeholder `YOUR_OPENWEATHER_API_KEY` with a real API key from https://openweathermap.org/.
- The Jenkinsfile references a credentials id `OPENWEATHER_API_KEY`. In your Jenkins, create a "Username/password" or "Secret text" credential and update the id as required.
