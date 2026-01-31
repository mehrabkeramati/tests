from main import get_weather
from main import add,divide
from main import UserManager
import pytest

def test_get_weather():
    assert get_weather(21) == "hot"
    assert get_weather(10) == "cold"


def test_add():
    assert add(-1,1) == 0, "-1 + 1 should be 0"
    assert add(-1,-2) == -3,"-1 - 2 should be -3"
    assert add(2,3) == 5
    assert add(0,0) ==0


def test_divide():
    with pytest.raises(ValueError, match="Can't divide by zero!"):
        divide(10,0)



@pytest.fixture   #runs before every test runs, creates a new fresh class, were not reusing anything at each test
def user_manager():
    #creates a fresh instance of usermanager before each test
    return UserManager


def test_add_user(user_manager):
    assert user_manager.add_user("john_doe","john@example.com") == True
    assert user_manager.get_user("john_doe") =="john@example.com"
    
def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe","john@example.com")
    with pytest.raises(ValueError):
        user_manager.add_user("john_doe","another@example.com")