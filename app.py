import os
import sqlite3
import subprocess
import pickle
import hashlib

from flask import Flask, request, redirect, make_response

app = Flask(__name__)

# CWE-798: Use of Hard-coded Credentials
DB_PASSWORD = "SuperSecretP@ssw0rd123"
API_SECRET_KEY = "TESTKEY_51Hc9f3aBcDeFgHiJkLmNoPqRsT"


@app.route("/user")
def get_user():
    # CWE-89: SQL Injection
    # Source: request.args (query string) -> Sink: cur.execute
    username = request.args.get("username")
    conn = sqlite3.connect("db.sqlite3")
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cur.execute(query)
    return str(cur.fetchone())


@app.route("/report")
def run_report():
    # CWE-78: OS Command Injection
    # Source: request.args -> Sink: subprocess.call(shell=True)
    cmd = request.args.get("cmd")
    subprocess.call("generate_report.sh " + cmd, shell=True)
    return "report generated"


@app.route("/file")
def read_file():
    # CWE-22: Path Traversal
    # Source: request.args -> Sink: open()
    filename = request.args.get("filename")
    with open(os.path.join("/var/app/uploads/", filename)) as f:
        return f.read()


@app.route("/redirect")
def open_redirect():
    # CWE-601: Open Redirect
    # Source: request.args -> Sink: redirect()
    target = request.args.get("next")
    return redirect(target)


@app.route("/load-session", methods=["POST"])
def load_session():
    # CWE-502: Deserialization of Untrusted Data
    # Source: request data (cookie/body) -> Sink: pickle.loads
    session_data = request.cookies.get("session_blob")
    obj = pickle.loads(session_data.encode("latin1"))
    return str(obj)


@app.route("/render")
def render_template_string_xss():
    # CWE-79: Reflected XSS (raw echo of user input into HTML response)
    # Source: request.args -> Sink: response body without encoding
    name = request.args.get("name")
    html = "<html><body>Hello, " + name + "</body></html>"
    resp = make_response(html)
    resp.headers["Content-Type"] = "text/html"
    return resp


def hash_password(password: str) -> str:
    # CWE-327: Use of a Broken/Risky Cryptographic Algorithm (MD5 for passwords)
    return hashlib.md5(password.encode()).hexdigest()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    stored_hash = hash_password(password)  # weak hashing, see CWE-327 above

    # CWE-89: SQL Injection (second sink, same source pattern)
    conn = sqlite3.connect("db.sqlite3")
    cur = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password_hash='{stored_hash}'"
    cur.execute(query)
    return str(cur.fetchone())


if __name__ == "__main__":
    # CWE-489 / debug enabled in what looks like a prod entrypoint
    app.run(host="0.0.0.0", debug=True)
