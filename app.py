from flask import Flask, render_template, request, jsonify
from flask_mysqldb import MySQL
from dotenv import load_dotenv
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():

    data = request.get_json()

    name = data['name']
    regno = data['regno']
    email = data['email']
    phone = data['phone']

    cursor = mysql.connection.cursor()

    query = """
    INSERT INTO students(name, regno, email, phone)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, regno, email, phone))
    mysql.connection.commit()
    cursor.close()

    return jsonify({
        "message": "Student Data Saved Successfully"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)