from flask import Flask, render_template
import os
import getpass

app = Flask(__name__)

@app.route("/")
def me_api():
    hostname = os.getenv("HOSTNAME", "Unknown Hostname")
    version = os.getenv("VERSION", "Unknown Version")
    userid = os.getuid()
    user = getpass.getuser()
    return {
        "hostname": hostname,
        "version": version,
        "userid": userid,
        "user": user
    }

@app.route("/health")
def health():
        return {
            "status": "healthy"
    }, 200

if __name__ == "__main__":
    app.run(debug=True, port=1337)
