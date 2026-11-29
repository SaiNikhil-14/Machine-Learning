from flask import Flask

#We created an object of the flask class.
app = Flask(__name__)

@app.route('/')     #decorator
def index():
    return "Hello world"

app.run()