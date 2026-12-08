# Weather App Using Python

## Project Description
A Python-based Weather Application that fetches real-time weather information and forecast details using the OpenWeather API.

## Features
- Live temperature
- Feels-like temperature
- Humidity
- Weather conditions
- Wind speed
- 5-day forecast data
- API error handling

## Technologies Used
- Python
- Requests
- Python-dotenv
- OpenWeather API

## Installation

Install the required libraries:

```bash
py -m pip install requests python-dotenv
```

## API Configuration

Create a `.env` file in the project folder and add:

```text
OPENWEATHER_API_KEY=your_api_key_here
```

Replace the placeholder with your own API key.

## Run the Application

```bash
py weather_app.py
```

Enter a city name to view its weather information.

## Security
The API key is stored locally in the `.env` file. The `.env` file is excluded from GitHub using `.gitignore`.

