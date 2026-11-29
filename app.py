import os
from datetime import datetime

from flask import Flask, render_template, request, session
from flask_socketio import SocketIO

from auth import auth, login_required
from models import db

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///chat.db"
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

db.init_app(app)
app.register_blueprint(auth)
with app.app_context():
    db.create_all()

socketio = SocketIO(app)
users = {}  # socket id -> username


def stamp():
    return datetime.now().strftime("%H:%M")


@app.route("/")
@login_required
def index():
    return render_template("chat.html", username=session["username"])


@socketio.on("connect")
def on_connect():
    name = session.get("username")
    if not name:
        return False  # reject sockets from logged-out users
    users[request.sid] = name
    socketio.emit("system", {"text": f"{name} joined", "time": stamp()})


@socketio.on("message")
def on_message(data):
    name = users.get(request.sid)
    text = (data.get("text") or "").strip()[:500]
    if not name or not text:
        return
    socketio.emit("message", {"user": name, "text": text, "time": stamp()})


@socketio.on("disconnect")
def on_disconnect():
    name = users.pop(request.sid, None)
    if name:
        socketio.emit("system", {"text": f"{name} left", "time": stamp()})


if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, use_reloader=False)
