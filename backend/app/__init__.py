from flask import Flask, redirect, url_for
from .config import Config
from .extensions import db, login_manager
from .models.admin import Admin
from .routes.auth import auth_bp
from .routes.dashboard import dashboard_bp

def create_app():
    app = Flask(
        __name__,
        template_folder="../../frontend/templates",
        static_folder="../../frontend/static"
    )

    # Configurações
    app.config.from_object(Config)

    # Extensões
    db.init_app(app)
    login_manager.init_app(app)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)

    # Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return Admin.query.get(int(user_id))

    # Rota raiz
    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    # Criação das tabelas
    with app.app_context():
        db.create_all()

    return app