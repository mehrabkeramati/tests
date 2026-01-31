from db import save_user
#we're going to mock the connection to the database so we dont need datanase
def test_save_user(mocker):
    mock_conn = mocker.patch("sqlite3.connect")
    mock_cursor = mock_conn.return_value.cursor.return_value
    
    save_user("Alice", 30)
    
    mock_conn.assert_called_once_with("users.db") #check to see if it performs the connection even though it doesn't need it since its fake
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO users (name,age) VALUES (?,?)",("Alice", 30)
    )