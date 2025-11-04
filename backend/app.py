from flask import Flask,render_template, request, redirect, url_for,jsonify
from pymongo import MongoClient
from urllib.parse import quote_plus
from bson.objectid import ObjectId
from flask_cors import CORS
import uuid
import hashlib


# URL-encode the username and password
encoded_username = quote_plus("tusharwdesai")
encoded_password = quote_plus("Tush@3030")

uri = f"mongodb+srv://{encoded_username}:{encoded_password}@luster0.sicg5af.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

#uri = "mongodb+srv://tusharwdesai:Tush@3030@cluster0.sicg5af.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(uri)
db = client['user_db']
collection = db['users']
todo_collection = db['todos']
app = Flask(__name__)

CORS(app)

def serialize_todo(todo):
    todo["_id"] = str(todo["_id"])
    return todo

@app.route('/todo')
def todo():
    # todos = todo_collection.find()
  
 data = [serialize_todo(t) for t in todo_collection.find()]
#  print(data)
 return jsonify(data), 200
  

@app.route('/submittodoitem', methods=['POST'])
def add_todo():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data received"}), 400

    item_id = data.get('item_id')
    item_name = data.get('item_name')
    item_desc = data.get('item_desc')
    # item_id = request.form.get('item_id')
    # item_name = request.form.get('item_name')
    # item_desc = request.form.get('item_desc')
    item_uuid = str(uuid.uuid4())
    item_hash = hashlib.sha256(f"{item_id}{item_name}{item_desc}".encode()).hexdigest()
    print("---Data Received---")
    print(item_name)

    if item_name and item_desc:
        todo_collection.insert_one({
           'item_id': item_id,
           'item_uuid': item_uuid,
            'item_hash': item_hash,
            'name': item_name,
            'description': item_desc
        })

    return todo()
    # return redirect(url_for('todo'))


@app.route("/")
def index():
 return render_template('index.html')

if __name__ == '__main__':
  app.run(port=4000,host='0.0.0.0',debug=True)