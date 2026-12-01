# Python Weather API

## Project Overview

This project is a Python application that retrieves current weather information using the Open-Meteo public REST API.

It makes an HTTP GET request, processes the JSON response, and displays the current temperature and wind speed.

## Technologies Used

- Python
- Requests library
- REST API
- JSON
- Open-Meteo API
- Git and GitHub

## Features

- Retrieves current weather information from a public API.
- Uses latitude and longitude to identify a location.
- Displays temperature in Fahrenheit.
- Displays current wind speed.
- Handles API request errors and unexpected response data.
- Uses a request timeout to avoid waiting indefinitely.

## Project Structure

```text
python-weather-api/
│
├── weather.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/SRUTHIRamu/python-weather-api.git
```

2. Navigate into the project:

```bash
cd python-weather-api
```

3. Create a virtual environment:

```bash
python3 -m venv venv
```

4. Activate the virtual environment on macOS:

```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python weather.py
```

## Sample Output

```text
Current Weather Information
---------------------------
Temperature: 67.4 °F
Wind Speed: 12.7 km/h
```

*Note: Actual weather values change depending on the API response and current conditions.*

## API Used

Open-Meteo: https://open-meteo.com/

## Author

Sruthi Mattapelly