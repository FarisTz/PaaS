from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from PaaS ,It's Faris Here doing Practical Session!"

if __name__ == "__main__":

    app.run()
