from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>you are gay</h1>
    <p>You are very gay</p>
    """

if __name__ == "__main__":
    app.run(debug=True)