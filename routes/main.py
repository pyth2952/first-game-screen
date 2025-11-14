from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user import User, db # type: ignore

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("main.home"))
    return redirect(url_for("auth.login"))

@main_bp.route("/home")
def home():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("home.html", user=session["user_id"])

@main_bp.route("/change_password", methods=["GET", "POST"])
def change_password():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.filter_by(user_id=session["user_id"]).first()

    if request.method == "POST":
        current_pw = request.form["current_password"]
        new_pw = request.form["new_password"]
        confirm_pw = request.form["confirm_password"]

        if not user.check_password(current_pw):
            flash("현재 비밀번호가 틀렸습니다.")
            return redirect(url_for("main.change_password"))

        if new_pw != confirm_pw:
            flash("새 비밀번호가 일치하지 않습니다.")
            return redirect(url_for("main.change_password"))

        user.set_password(new_pw)
        db.session.commit()
        flash("비밀번호가 변경되었습니다.")
        return redirect(url_for("main.home"))

    return render_template("change_password.html")

@main_bp.route("/delete_account", methods=["GET", "POST"])
def delete_account():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.filter_by(user_id=session["user_id"]).first()

    if request.method == "POST":
        password = request.form["password"]
        if not user.check_password(password):
            flash("비밀번호가 틀렸습니다.")
            return redirect(url_for("main.delete_account"))

        db.session.delete(user)
        db.session.commit()
        session.pop("user_id", None)
        flash("회원 탈퇴 완료.")
        return redirect(url_for("auth.login"))

    return render_template("delete_account.html")

@main_bp.route("/game")
def game():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("game.html")
