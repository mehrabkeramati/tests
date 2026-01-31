import pytest
from mock import get_weather

def test_get_weather(mocker):
    mock_get = mocker.patch("mock.requests.get") #we're kinda faking what the mock.py can return
    
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"temperature": 25, "condition": "Sunny"} #return value of json equal to that
    
    #call function
    result = get_weather("Dubai")
    
    #Assertions
    assert result == {"temperature": 25, "condition": "Sunny"}
    mock_get.assert_called_once_with("https://api.weather.com/v1/Dubai") #check if the mock got called
    