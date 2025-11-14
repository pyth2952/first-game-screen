from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.user import User, db # type: ignore

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user_id = request.form["userid"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if User.query.filter_by(user_id=user_id).first():
            flash("이미 존재하는 아이디입니다.")
            return redirect(url_for("auth.register"))

        if password != confirm:
            flash("비밀번호가 일치하지 않습니다.")
            return redirect(url_for("auth.register"))

        new_user = User(user_id=user_id)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        flash("회원가입 완료! 로그인 해주세요.")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_id = request.form["userid"]
        password = request.form["password"]

        user = User.query.filter_by(user_id=user_id).first()
        if user and user.check_password(password):
            session["user_id"] = user.user_id
            flash("로그인 성공!")
            return redirect(url_for("main.home"))
        else:
            flash("아이디 또는 비밀번호가 잘못되었습니다.")
            return redirect(url_for("auth.login"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.pop("user_id", None)
    flash("로그아웃 되었습니다.")
    return redirect(url_for("auth.login"))
