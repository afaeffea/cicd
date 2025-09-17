from flask import Flask
import requests
from requests.auth import HTTPBasicAuth
app = Flask(__name__)
app.config['TESTING'] = True

@app.route('/')
def hello():
    print("Hello, CI/CD World!")
<<<<<<< HEAD
=======
    return "Hello, CI/CD World!"
>>>>>>> main

JENKINS_URL = "http://localhost:8080"
JOB_NAME = "cicd"
USER = "admin"
TOKEN = "110e19e7a3a2c1a1bf376d36c85e63117a"

url = f"{JENKINS_URL}/job/{JOB_NAME}/build"
response = requests.post(url, auth=HTTPBasicAuth(USER, TOKEN))

print(response.status_code)
