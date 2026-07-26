from flask import Flask, request
from app.config import Config
from app.extensions import db, jwt, migrate
from app.routes.main_routes import main_bp
from app.routes.employee_routes import employee_bp
from app.routes.auth_routes import auth_bp
from app.models import User
from app.errors import register_error_handlers
import logging
def create_app():
    app = Flask(__name__)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    app.config.from_object(Config)
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    register_error_handlers(app)
    @app.before_request
    def log_request():
        app.logger.info(
            f"{request.method} {request.path}"
        )
    app.register_blueprint(main_bp)
    app.register_blueprint(employee_bp, url_prefix="/api/v1/employees")
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    return app