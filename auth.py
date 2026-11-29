import re
from functools import wraps

from flask import Blueprint, redirect, render_template, request, session, url_for

from models import User, db

auth = Blueprint("auth", __name__)
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped


def find_user(username):
    return User.query.filter(db.func.lower(User.username) == username.lower()).first()


@auth.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not USERNAME_RE.match(username):
            error = "Username must be 3-20 letters, numbers or underscores."
        elif not 8 <= len(password) <= 72:
            error = "Password must be 8-72 characters."
        elif find_user(username):
            error = "That username is taken."
        else:
            user = User(username=username)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("auth.login", registered=1))
    return render_template("register.html", error=error)


@auth.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        user = find_user(request.form.get("username", "").strip())
        if user and user.check_password(request.form.get("password", "")):
            session.clear()
            session["user_id"] = user.id
            session["username"] = user.username
            return redirect(url_for("index"))
        error = "Invalid username or password."
    return render_template("login.html", error=error, registered=request.args.get("registered"))


@auth.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))