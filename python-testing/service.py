import requests

class APIClient:
    #simuates an external API client.
    def get_user_data(self,user_id):
        response = requests.get(f"https://api.examples.com/users/{user_id}")
        if response.status_code ==200:
            return response.json()
        raise ValueError("API request failed")
    
class UserService:
    #uses APIClient to fetch userdata and process it.
    
    def __init__(self,api_client):
        self.api_client = api_client #dependency injection
    
    def get_username(self,user_id):
        #fetches a user and returns their username in uppercase!
        user_data = self.api_client.get_user_data(user_id) #calls APICLient
        return user_data["name"].upper()