import getpass
import os

from flask import Flask

app = Flask(__name__)

# Returns the hostname, version, user ID, and username of the application as a JSON response.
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
    }, 200

# Always return a 200 OK response for the /health endpoint to indicate that the application is healthy
@app.route("/health")
def health():
        return {
            "status": "healthy"
    }, 200

if __name__ == "__main__":
    app.run(debug=True, port=1337)
