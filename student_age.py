#!/usr/bin/env python3
from flask import Flask, jsonify
from flask import abort
from flask import make_response
from flask import request
from flask import url_for
from flask_httpauth import HTTPBasicAuth
from flask import g, session, redirect, url_for
import json
import os

auth = HTTPBasicAuth()
app = Flask(__name__)
app.debug = True

@auth.get_password
def get_password(username):
    if username == 'toto':
        return 'python'
    return None
@auth.error_handler
def unauthorized():
    return make_response(jsonify({'error': 'Unauthorized access'}), 401)

# Use os.getenv with a default value to safely get the environment variable
student_age_file_path = os.getenv('student_age_file_path', '/data/student_age.json')

# The following block is moved inside a function or a try/except block 
# to handle cases where the file might not exist when the app first starts.
# For simplicity here, we assume the file will be mounted (see Docker instructions).

# Load data initially
try:
    with open(student_age_file_path, "r") as student_age_file:
        student_age = json.load(student_age_file)
except FileNotFoundError:
    print(f"Warning: {student_age_file_path} not found. Starting with empty data.")
    student_age = {}


@app.route('/pozos/api/v1.0/get_student_ages', methods=['GET'])
@auth.login_required
def get_student_ages():
    # In a real app, you might reload the data here to ensure it's fresh if the file changes externally
    return jsonify({'student_ages': student_age })

@app.route('/pozos/api/v1.0/get_student_ages/<student_name>', methods=['GET'])
@auth.login_required
def get_student_age(student_name):
    if student_name not in student_age:
        abort(404)
    if student_name in student_age:
      age = student_age[student_name]
      del student_age[student_name]
      # Write updated data back to the file
      with open(student_age_file_path, 'w') as student_age_file:
        json.dump(student_age, student_age_file, indent=4, ensure_ascii=False)
    return str(age) # Ensure return type is a string or JSON response
@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found'}), 404)

if __name__ == '__main__':
    # Flask in production should use a WSGI server like Gunicorn
    # For development within Docker, this is fine.
    app.run(debug=True, host='0.0.0.0')
