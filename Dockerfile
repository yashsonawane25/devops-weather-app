# Dockerfile for DevOps Weather App
# Builds a lightweight container with the Flask app.
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy files
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port used by Flask
EXPOSE 5000

# Default command to run the app
# Use environment variable OPENWEATHER_API_KEY to provide API key at runtime.
CMD ["python", "app.py"]
