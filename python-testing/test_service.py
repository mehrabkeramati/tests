import pytest
from service import UserService,APIClient

def test_get_username_with_mock(mocker):
    mock_api_client = mocker.Mock(spec=APIClient) #create a mock API client class
    
    #mock get_user_data tp return a fake user
    mock_api_client.get_user_data.return_value = {"id": 1, "name": "Alice"}
    
    service = UserService(mock_api_client) #inject mock api client
    
    result = service.get_username(1) #call method that depends on the mock
    
    #Assertions
    assert result == "ALICE" #check if processing was done correctly
    mock_api_client.get_user_data.assert_called_once_with(1) #ensure correct API call
    