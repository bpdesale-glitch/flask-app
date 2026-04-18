from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return " Hello Cloud "
if __name__ == "_main__":
    app.run()