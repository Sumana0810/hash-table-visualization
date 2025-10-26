from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

hash_table = []
TABLE_SIZE = 10

def hash_function(key):
    return key % TABLE_SIZE

@app.route("/init", methods=["POST"])
def init_table():
    global hash_table, TABLE_SIZE
    data = request.get_json()
    TABLE_SIZE = data.get("size", 10)
    hash_table = [None] * TABLE_SIZE
    return jsonify({"message": f"Hash table initialized with size {TABLE_SIZE}", "table": hash_table})

@app.route("/insert", methods=["POST"])
def insert():
    global hash_table
    key = request.get_json().get("key")
    index = hash_function(key)
    original_index = index
    while hash_table[index] is not None:
        index = (index + 1) % TABLE_SIZE
        if index == original_index:
            return jsonify({"message": "Table is full"}), 400
    hash_table[index] = key
    return jsonify({"message": f"Inserted {key}", "table": hash_table})

@app.route("/delete", methods=["POST"])
def delete():
    global hash_table
    key = request.get_json().get("key")
    index = hash_function(key)
    original_index = index
    while hash_table[index] != key:
        index = (index + 1) % TABLE_SIZE
        if index == original_index or hash_table[index] is None:
            return jsonify({"message": f"{key} not found"}), 404
    hash_table[index] = None
    return jsonify({"message": f"Deleted {key}", "table": hash_table})

@app.route("/search", methods=["GET"])
def search():
    key = int(request.args.get("key"))
    index = hash_function(key)
    original_index = index
    steps = 0
    while hash_table[index] != key:
        steps += 1
        index = (index + 1) % TABLE_SIZE
        if index == original_index or hash_table[index] is None:
            return jsonify({"found": False, "steps": steps})
    return jsonify({"found": True, "index": index, "steps": steps})

@app.route("/get_table", methods=["GET"])
def get_table():
    return jsonify({"table": hash_table})

if __name__ == "__main__":
    app.run(debug=True)
