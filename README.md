# Weather API

A Flask web application that displays real-time weather information for any city using the OpenWeatherMap API.

## Features

- Search weather by city name
- Display current temperature, humidity, wind speed, and more
- Shows geographic coordinates (latitude/longitude)
- Real-time updates with current date and time

## Setup

### Prerequisites
- Python 3.7+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/WeatherAPI.git
cd WeatherAPI
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Get an API key from [OpenWeatherMap](https://openweathermap.org/api) and create a `.env` file:
```bash
OPENWEATHER_API_KEY=your_api_key_here
```

5. Run the application:
```bash
python app.py
```

6. Open your browser and navigate to `http://localhost:5000`

## Usage

- Enter a city name in the search box
- Click search to view current weather conditions
- The app displays temperature, feels-like temperature, humidity, pressure, and wind speed

## API

This project uses the [OpenWeatherMap Current Weather API](https://openweathermap.org/current).

## License

MIT License - feel free to use this project for your own purposes.

## Author

Your Name
