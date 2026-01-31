from flask import Flask, jsonfy, request

app = Flask(__name__)

#simulated database
users = {}

@app.route('/users/<int:usesr_id>',methods=['GET'])
def get_user(user_id):
    #returns user info by ID
    user = users.get(user_id)
    if user:
        return jsonfy({"id": user_id,"name": user}),200
    return jsonfy({"error": "User not found"}), 404

@app.route('/users', methods=['POST'])
def add_user():
    #adds a new user
    data = request.json
    user_id = data.get("id")
    name = data.get("name")
    
    if not user_id or not name:
        return jsonfy({"error": "Invalid data"}), 400
    
    if user_id in users:
        return jsonfy({"error": "User already exists"}), 400
    
    users[user_id] = name
    return jsonfy({"id": user_id, "name": name}), 201