from flask import Flask
import os
from extensions import db, login_manager
from routes import auth_bp, profile_bp, dashboard_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "secret123"  # Change in production!

    # MySQL database connection
    db_user = os.getenv("DB_USER", "root")
    db_password = os.getenv("DB_PASSWORD", "12345")
    db_host = os.getenv("DB_HOST", "LocalPC-MySQL")
    db_name = os.getenv("DB_NAME", "kaizen")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}"

    # MySQL database connection
    # app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:12345@LocalPC-MySQL/kaizen"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=3000, debug=True)