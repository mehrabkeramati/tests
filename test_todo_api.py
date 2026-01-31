import requests
import uuid 
#universally unique identifier-> good for creating random strings
ENDPOINT = "https://todo.pixegami.io"

response = requests.get(ENDPOINT)
print(response)

#in terminal python .\test_todo_api.py

data = response.json()
print(data) #to get the API message from website

status_code = response.status_code
print(status_code)
"""
status codes: HTTP status codes search it for more info!
informational responses 100-199 --> rarely happens
successful responses 200-299 --> showing messages e.g now!
redirection messages 300-399 --> URL redirects somwhere
client error responses 400-499 --> the caller of API did sth wrong
server error responses 500-599 --> sth wrong with server
"""

def test_can_call_endpoint():
    response = requests.get(ENDPOINT)
    assert response.status_code == 200 #only pass if the call to endpoint was successful


def test_can_create_task():
    payload = new_task_payload()
#from the website "https://todo.pixegami.io/docs" and then PUT section
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    data = create_task_response.json()
    print(data)
 
#to make pytest actually print sth we gotta add another flag to python -m pytest -v and that is -s
#we're not sure it's actually working, so we need to get the task we just created

    task_id = data["task"]["task_id"]
    get_task_response = get_task(task_id)
    
    assert get_task_response.status_code == 200
    get_task_data = get_task_response.json()
    print(get_task_data)
    assert get_task_data["content"] == payload["content"]
    assert get_task_data["user_id"] == payload["user_id"]
    
    
    
    
def test_can_update_task():
    #create a task, update it and validate to see the update get through
    #first we create some helper functions to get the task and create the task
    payload = new_task_payload() 
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    task_id = create_task_response.json()["task"]["task_id"]
    #update the task
    new_payload = {
        "user_id":payload["user_id"],
        "task_id": task_id,
        "content": "my updated content",  
        "is_done": True,
    }
    update_task_response = update_task(new_payload)
    assert update_task_response.status_code == 200
    
    #validate
    get_task_response = get_task(task_id)
    assert get_task_response.status_code == 200
    get_task_data = get_task_response.json()
    assert get_task_data["content"] == new_payload["content"]
    assert get_task_data["is_done"] == new_payload["is_done"]


def test_can_list_tasks():
    #just the number of tasks are equal or no
    #we have to create a new user because we have run other tests before,
    #so this user has created many tasks before and it's not equal to 3!
    #lets use uuid to give a random string to each user when a new task is created
    n = 3
    payload = new_task_payload()
    for _ in range(n):
        create_task_response = create_task(payload)
        assert create_task_response.status_code == 200
        #by now we created 3 tasks for the user
        
    user_id = payload["user_id"]
    list_task_response = list_tasks(user_id)
    assert list_task_response.status_code == 200
    data = list_task_response.json()
    print(data)
    
    tasks = data["tasks"]
    assert len(tasks) == n

"""if we want to run only one test from this file:
in terminal=>
python -m pytest -v -s .\test_todo_api.py::name of function!
for example: python -m pytest -v -s .\test_todo_api.py::test_can_list_tasks
"""

def test_can_delete_task():
    #create a task,delete the task, get the task and check that is not found
    payload = new_task_payload()
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    task_id = create_task_response.json()["task"]["task_id"]
    
    delete_task_response = delete_task(task_id)
    assert delete_task_response.status_code == 200
    
    get_task_response = get_task(task_id)
    print(get_task_response.status_code)
    assert get_task_response.status_code == 404













def create_task(payload):
    return requests.put(ENDPOINT + "/create-task", json=payload)
        
def get_task(task_id):
    return requests.get(ENDPOINT + f"/get-task/{task_id}")
       

def update_task(payload):
    return requests.put(ENDPOINT + "/update-task", json=payload)
    
    
def list_tasks(user_id):
    return requests.get(ENDPOINT + f"/list-tasks/{user_id}")  
    

def new_task_payload():
    user_id = f"test_user_{uuid.uuid4().hex}" #create a uuid random string, get the hexiadecimal string of it. append it to test_user_
    content = f"test_content_{uuid.uuid4().hex}"
    print(f"Creating task for user {user_id} with content {content}")
    return{
  "content": content,
  "user_id": user_id,
  #"task_id": "test_user_id", #this one is not needed, it's server side!
  "is_done": False,
}    
    
   
def delete_task(task_id):
    return requests.delete(ENDPOINT + f"/delete-task/{task_id}")  