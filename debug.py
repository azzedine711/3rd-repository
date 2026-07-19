from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)


@app.route("/user/<name>")
def get_user(name):

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
CREAT TABLE users IF BOT EXIST:
            name TEXT,
            age INTEGER
""")   
    cursor.commit()

    cursor.execute(
        "SELECT name, age FROM users WHERE name = ?",
        (name,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return jsonify({
            "status": "sucsess",
            "user": {
                "name": user[0],
                "age": user[1]
            }
        }), 200

    return jsonify({
        "status": "error",
        "message": "User not found"
    }), 404


app.run(debug=True)