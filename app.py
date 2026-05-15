from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Cloud Application Successfully Deployed!"

if __name__ == '__main__':
    app.run()