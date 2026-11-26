import os
import uuid
from functools import wraps

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, session, g,
    current_app
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from werkzeug.utils import secure_filename

from flaskr.models import db, User


bp = Blueprint("auth", __name__, url_prefix="/auth")

def login_required(view):

    @wraps(view)
    def wrapped_view(**kwargs):

        if g.user is None:
            return redirect(url_for("auth.login"))

        return view(**kwargs)

    return wrapped_view


def salvar_imagem(arquivo):

    if not arquivo or arquivo.filename == "":
        return None

    nome_seguro = secure_filename(arquivo.filename)

    extensao = os.path.splitext(nome_seguro)[1].lower()

    extensoes_permitidas = [".png", ".jpg", ".jpeg", ".gif", ".webp"]

    if extensao not in extensoes_permitidas:
        return None

    nome_arquivo = f"{uuid.uuid4().hex}{extensao}"

    pasta = os.path.join(
        current_app.static_folder,
        "uploads"
    )

    os.makedirs(pasta, exist_ok=True)

    arquivo.save(os.path.join(pasta, nome_arquivo))

    return nome_arquivo


@bp.before_app_request
def carregar_usuario_logado():

    user_id = session.get("user_id")

    if user_id is None:
        g.user = None
    else:
        g.user = db.session.get(User, user_id)


@bp.route("/register", methods=("GET", "POST"))
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        arquivo_avatar = request.files.get("avatar")

        erro = None

        if not username:
            erro = "O nome de usuário é obrigatório."

        elif not password:
            erro = "A senha é obrigatória."

        elif User.query.filter_by(username=username).first():
            erro = "Este usuário já está cadastrado."

        if erro is None:

            avatar = salvar_imagem(arquivo_avatar)

            usuario = User(
                username=username,
                password=generate_password_hash(password),
                avatar=avatar
            )

            db.session.add(usuario)
            db.session.commit()

            flash("Cadastro realizado com sucesso!")

            return redirect(url_for("auth.login"))

        flash(erro)

    return render_template("auth/register.html")


@bp.route("/login", methods=("GET", "POST"))
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        usuario = User.query.filter_by(
            username=username
        ).first()

        erro = None

        if usuario is None:
            erro = "Usuário não encontrado."

        elif not check_password_hash(usuario.password, password):
            erro = "Senha incorreta."

        if erro is None:

            session.clear()
            session["user_id"] = usuario.id

            return redirect(url_for("blog.index"))

        flash(erro)

    return render_template("auth/login.html")


@bp.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("blog.index"))