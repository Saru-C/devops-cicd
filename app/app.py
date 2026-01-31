from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "End-to-End CI/CD DevOps Project 🚀"

app.run(host='0.0.0.0', port=5000)
