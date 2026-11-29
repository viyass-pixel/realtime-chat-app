import os
from datetime import datetime

from flask import Flask, render_template, request
from flask_socketio import SocketIO

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
socketio = SocketIO(app)

users = {}  # socket id -> username


def stamp():
    return datetime.now().strftime("%H:%M")


@app.route("/")
def index():
    return render_template("chat.html")


@socketio.on("join")
def on_join(data):
    name = (data.get("username") or "").strip()[:20]
    if not name:
        return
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