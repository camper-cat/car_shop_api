from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from config import Config

db = SQLAlchemy()
ma = Marshmallow()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Ініціалізація розширень
    db.init_app(app)
    ma.init_app(app)

    # Імпорт моделей (ВАЖЛИВО для create_all)
    from app.models import Car

    # Реєстрація HTML blueprint
    from app.routes.main import main
    app.register_blueprint(main)

    # Реєстрація API blueprint
    from app.routes.api import api
    app.register_blueprint(api)

    return app
