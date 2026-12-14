import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from flask import Flask, jsonify
from app.config import Config
from app.extensions import db, migrate, cors

def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)
    Path(app.config["ARTIFACT_DIR"]).mkdir(parents=True, exist_ok=True)
    Path(app.config["REPORT_DIR"]).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    from app.routes.books import bp as books_bp
    from app.routes.ratings import bp as ratings_bp
    from app.routes.recommendations import bp as recommendations_bp
    from app.routes.ml import bp as ml_bp
    from app.routes.users import bp as users_bp
    app.register_blueprint(books_bp, url_prefix="/api/books")
    app.register_blueprint(ratings_bp, url_prefix="/api/ratings")
    app.register_blueprint(recommendations_bp, url_prefix="/api/recommendations")
    app.register_blueprint(ml_bp, url_prefix="/api/ml")
    app.register_blueprint(users_bp, url_prefix="/api/users")

    @app.get("/api/health")
    def health():
        return jsonify({
            "success": True,
            "status": "ok",
            "data": {"status": "ok"}
        }), 200

    @app.errorhandler(404)
    def not_found(_):
        return jsonify({"success": False, "error": {"code": "not_found", "message": "Resource not found"}}), 404

    @app.errorhandler(500)
    def internal_error(_):
        app.logger.exception("Unhandled server error")
        return jsonify({"success": False, "error": {"code": "internal_error", "message": "Internal server error"}}), 500

    handler = RotatingFileHandler("app.log", maxBytes=1_000_000, backupCount=3)
    handler.setLevel(getattr(logging, app.config["LOG_LEVEL"].upper(), logging.INFO))
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    if not app.logger.handlers:
        app.logger.addHandler(handler)
    app.logger.setLevel(getattr(logging, app.config["LOG_LEVEL"].upper(), logging.INFO))
    return app
