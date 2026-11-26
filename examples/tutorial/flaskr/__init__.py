import os
from flask import Flask

from flaskr.models import db


def create_app(test_config=None):

    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY="dev",
        SQLALCHEMY_DATABASE_URI="sqlite:///flaskr_sqlalchemy.sqlite",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        MAX_CONTENT_LENGTH=5 * 1024 * 1024
    )

    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    os.makedirs(
        os.path.join(app.static_folder, "uploads"),
        exist_ok=True
    )

    db.init_app(app)

    with app.app_context():
        db.create_all()

    from flaskr import auth
    app.register_blueprint(auth.bp)

    from flaskr import blog
    app.register_blueprint(blog.bp)

    from flaskr import calculos
    app.register_blueprint(calculos.bp)

    return app