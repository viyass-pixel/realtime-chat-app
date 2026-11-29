# Real-Time Chat App
 
A real-time web chat application built with **Flask-SocketIO**, with user registration, login and bcrypt-hashed passwords stored in SQLite.
 
> Status: work in progress. Rooms, message history, notifications and emoji support are on the roadmap below.
 
## Features
 
- Real-time, bidirectional messaging over WebSockets (Socket.IO)
- Timestamped messages, e.g. `[14:35] Alice: Hello`
- Join and leave notices when users connect or disconnect
- User registration and login (username + password)
- Passwords hashed with bcrypt, never stored in plain text
- Chat connections are rejected for logged-out users
- Output is rendered with `textContent`, so message text can't inject HTML or scripts
## Roadmap
 
- [ ] Multiple chat rooms (create / join by name)
- [ ] Message history loaded when joining a room
- [ ] Desktop notifications when the window is not focused
- [ ] Emoji shortcodes (`:smile:` to 😄)
- [ ] Deployment (live demo link)
## Tech stack
 
- Python 3, Flask
- Flask-SocketIO + simple-websocket
- Flask-SQLAlchemy with SQLite
- bcrypt
- Plain HTML, CSS and JavaScript frontend
## Getting started
 
```bash
git clone https://github.com/viyass-pixel/realtime-chat-app.git
cd realtime-chat-app
 
python -m venv venv
# Windows:  venv\Scripts\activate
# macOS/Linux:  source venv/bin/activate
 
pip install -r requirements.txt
python app.py
```
 
Open http://127.0.0.1:5000, register an account, and log in.
To try two users on one machine, use a normal window and an incognito window.
 
Optional: set a real secret key before running anywhere other than your own machine.
 
```bash
# Windows (cmd):  set SECRET_KEY=your-long-random-string
# macOS/Linux:    export SECRET_KEY=your-long-random-string
```
 
## Project structure
 
```
realtime-chat-app/
├── app.py            # Flask app, Socket.IO events
├── models.py         # User model (SQLAlchemy)
├── auth.py           # register / login / logout routes
├── requirements.txt
├── templates/        # chat, login, register pages
└── static/           # Socket.IO client script
```
 
## Security and privacy notes
 
What the app stores and processes:
 
| Data | Where | How |
|------|-------|-----|
| Username | SQLite (`instance/chat.db`) | Plain text; visible to other users in chat |
| Password | SQLite (`instance/chat.db`) | bcrypt hash only (salted); the plain password is never stored |
| Chat messages | Server memory, in transit only | Broadcast to connected users and **not saved** yet; they are lost when the server restarts |
| Login session | Browser cookie | Flask signed session cookie holding user id and username (signed, not encrypted) |
 
What is **not** protected (known limitations):
 
- **No end-to-end encryption.** The server can read every message.
- **No TLS by default.** Locally the app runs over plain HTTP, so traffic is unencrypted. Encryption in transit only exists when deployed behind HTTPS (most hosts provide this).
- **No CSRF tokens** on the login, register and logout forms yet. The session cookie uses `SameSite=Lax`, which reduces the risk but is not a full defence.
- **No rate limiting** on login attempts or message sending yet.
- When message history is added, messages will be stored in plain text in SQLite, and this README will be updated.
## Author
 
Viyass — [GitHub](https://github.com/viyass-pixel)
 
