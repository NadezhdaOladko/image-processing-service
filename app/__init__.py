from flask import Flask

from app.database import close_db, init_db
from app.routes.images import images_bp
from app.routes.subscriptions import subscriptions_bp


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object('config')

    if test_config is not None:
        app.config.update(test_config)

    app.teardown_appcontext(close_db)

    app.register_blueprint(images_bp)
    app.register_blueprint(subscriptions_bp)

    with app.app_context():
        init_db()

    return app