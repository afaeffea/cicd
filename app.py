from flask import Flask
app = Flask(__name__)
app.config['TESTING'] = True

@app.route('/')
def hello():
    print("Hello, CI/CD World!")
    return "Hello, CI/CD World!"