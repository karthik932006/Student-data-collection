from flask import Flask, render_template, request, jsonify
from flask_mysqldb import MySQL
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST')
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB')

mysql = MySQL(app)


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


if __name__ == '__main__':
    app.run(debug=True)