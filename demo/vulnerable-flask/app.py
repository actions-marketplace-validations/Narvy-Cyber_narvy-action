# Deliberately vulnerable app for the action self-test. Never deploy.
# Kept outside tests/: narvy-cli treats test folders inside a git repository as non-production code.
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def user():
    q = "SELECT * FROM users WHERE name = '" + request.args["n"] + "'"
    sqlite3.connect("x.db").execute(q)
    subprocess.call("ping " + request.args["h"], shell=True)
    return "ok"
