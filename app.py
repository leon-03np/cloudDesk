
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<body style="backgroundcolor:"gray" color:"red">    
<h1>Welcome to CloudDesk!</h1>
    <p>Our SaaS application is running successfully.</p>
    <p>DevOps learning project - Version 1.0</p>
</body>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
