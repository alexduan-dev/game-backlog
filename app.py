from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "My game Backlog"


@app.route("/about")
def about():
    return "A site for tracking the games I play"





if __name__ == "__main__":
    app.run(debug=True)
