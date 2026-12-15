from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

users = {}   # stores username and hashed password


@app.route("/register", methods=["GET", "POST"])
def register():
    username = request.args.get("username")
    password = request.args.get("password")

    if not username or not password:
        return jsonify({"message": "username and password required"}), 400

    if username in users:
        return jsonify({"message": "User already exists"}), 409

    users[username] = generate_password_hash(password)   # save the hash, not the password
    return jsonify({"message": "User registered"}), 201


@app.route("/login", methods=["GET", "POST"])
def login():
    username = request.args.get("username")
    password = request.args.get("password")

    stored_hash = users.get(username)

    if stored_hash and check_password_hash(stored_hash, password):
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Wrong username or password"}), 401


if __name__ == "__main__":
    app.run(debug=True)