# This is the flask application just for the testing and leaning purpose only
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Linux Web Server Lab</title>
        </head>
        <body>
            <h1>My Kali Web Server</h1>
            <p>Nginx and Python Flask are working!</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
