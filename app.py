import json, os, secrets
from functools import wraps
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, session, abort

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "cake19")  # change this
DATA = Path(__file__).with_name("wishes.json")

DEFAULTS = {
    "name": "COLIN GREGORY CHANCE ;)",
    "wishes": [
        "I wish you find MAD,PASSIONATE,EXTRAORDINARY LOVEEE FOR YOURSELF",
        "I wish for you energy to chase your dreams,HAPPINESS that multiplies and prosperity throughout the year.",
        "I wish everything works out for YOUU.",
        "I wish you would never regret anything in life.",
        "I wish you could percieve yourself like I do.",
        "I wish everything will work out for you just the moment you need it the most.",
        "May every exam feel a little easier.",
        "May you travel somewhere new.",
        "I wish everyone to be happy just like you want them to be.",
        "May your ideas turn into real things.",
        "May you be proud of how far you've come.",
        "I wish life actually works out for you.",
        "I wish that you all learn the instruments you want!!!.",
        "May your friendships grow stronger and you can go on your friend dates ;).",
        "May you have quiet, happy mornings.",
        "May you be brave enough to try and you have someone like me always with you who can make you push your limits",
        "May luck be on your side everytime your intentions are for good.",
        "May you feel loved every single day.",
        "May you start to love yourself more and more and moree and beee proud of yourselff.",
        "Happy 20th! I wish you a kinder sea...",
    ],
}

def load():
    if DATA.exists():
        return json.loads(DATA.read_text(encoding="utf-8"))
    return DEFAULTS

def save(data):
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def csrf_token():
    session.setdefault("csrf", secrets.token_hex(16))
    return session["csrf"]

app.jinja_env.globals["csrf_token"] = csrf_token

@app.before_request
def check_csrf():
    if request.method == "POST" and request.form.get("csrf") != session.get("csrf"):
        abort(400)

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def home():
    return render_template("index.html", **load())

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if secrets.compare_digest(request.form.get("password", "").encode(), ADMIN_PASSWORD.encode()):
            session["admin"] = True
            return redirect(url_for("admin"))
        error = "Wrong password. Try again."
    return render_template("login.html", error=error)

@app.route("/admin", methods=["GET", "POST"])
@login_required
def admin():
    data, saved = load(), False
    if request.method == "POST":
        data = {
            "name": request.form.get("name", "").strip() or DEFAULTS["name"],
            "wishes": [request.form.get(f"wish{i}", "").strip() or DEFAULTS["wishes"][i]
                       for i in range(19)],
        }
        save(data)
        saved = True
    return render_template("admin.html", saved=saved, **data)

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
