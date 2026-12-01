
from unittest.mock import Mock, patch

from weather import get_weather


@patch("weather.requests.get")
def test_get_weather_success(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {
        "current": {
            "temperature_2m": 67.4,
            "wind_speed_10m": 12.7
        }
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    get_weather(32.7767, -96.7970)

    mock_get.assert_called_once()

@patch("weather.requests.get")
def test_get_weather_api_error(mock_get):
    import requests

    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Unable to connect to API"
    )

    get_weather(32.7767, -96.7970)

    mock_get.assert_called_once()

@patch("weather.requests.get")
def test_get_weather_prints_temperature_and_wind(mock_get, capsys):
    mock_response = Mock()

    mock_response.json.return_value = {
        "current": {
            "temperature_2m": 67.4,
            "wind_speed_10m": 12.7
        }
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    get_weather(32.7767, -96.7970)

    captured = capsys.readouterr()

    assert "67.4" in captured.out
    assert "12.7" in captured.out
