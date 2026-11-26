
import os
import uuid

from functools import wraps

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, g, abort,
    current_app
)

from werkzeug.utils import secure_filename

from flaskr.models import db, Post
from flaskr.auth import login_required


bp = Blueprint("blog", __name__)


def salvar_imagem(arquivo):

    if not arquivo or arquivo.filename == "":
        return None

    nome_seguro = secure_filename(arquivo.filename)
    extensao = os.path.splitext(nome_seguro)[1].lower()

    extensoes_permitidas = [
        ".png", ".jpg", ".jpeg", ".gif", ".webp"
    ]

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


def obter_post(id):

    post = db.session.get(Post, id)

    if post is None:
        abort(404)

    if post.author_id != g.user.id:
        abort(403)

    return post


@bp.route("/")
def index():

    posts = Post.query.order_by(
        Post.created.desc()
    ).all()

    return render_template(
        "blog/index.html",
        posts=posts
    )


@bp.route("/create", methods=("GET", "POST"))
@login_required
def create():

    if request.method == "POST":

        title = request.form["title"]
        body = request.form["body"]

        arquivo = request.files.get("imagem_post")

        erro = None

        if not title:
            erro = "O título é obrigatório."

        elif not body:
            erro = "O conteúdo é obrigatório."

        imagem = None

        if erro is None and arquivo and arquivo.filename:

            imagem = salvar_imagem(arquivo)

            if imagem is None:
                erro = "Formato de imagem inválido."

        if erro is None:

            post = Post(
                title=title,
                body=body,
                author_id=g.user.id,
                imagem_post=imagem
            )

            db.session.add(post)
            db.session.commit()

            flash("Publicação criada com sucesso!")

            return redirect(url_for("blog.index"))

        flash(erro)

    return render_template("blog/create.html")


@bp.route("/<int:id>/update", methods=("GET", "POST"))
@login_required
def update(id):

    post = obter_post(id)

    if request.method == "POST":

        title = request.form["title"]
        body = request.form["body"]

        arquivo = request.files.get("imagem_post")

        erro = None

        if not title:
            erro = "O título é obrigatório."

        elif not body:
            erro = "O conteúdo é obrigatório."

        if erro is None and arquivo and arquivo.filename:

            imagem = salvar_imagem(arquivo)

            if imagem is None:
                erro = "Formato de imagem inválido."
            else:
                post.imagem_post = imagem

        if erro is None:

            post.title = title
            post.body = body

            db.session.commit()

            flash("Publicação atualizada!")

            return redirect(url_for("blog.index"))

        flash(erro)

    return render_template(
        "blog/update.html",
        post=post
    )


@bp.route("/<int:id>/delete", methods=("POST",))
@login_required
def delete(id):

    post = obter_post(id)

    db.session.delete(post)
    db.session.commit()

    flash("Publicação excluída!")

    return redirect(url_for("blog.index"))
