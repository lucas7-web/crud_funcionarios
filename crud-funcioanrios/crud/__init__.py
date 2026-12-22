from flask import Flask
from crud.db import db
from flask_login import LoginManager

app = Flask(__name__)
app.config['SECRET_KEY'] = '1234'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///funcionarios.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)
loginmanager = LoginManager()
loginmanager.login_view = "login"
loginmanager.init_app(app)

with app.app_context():
    from . import models
    db.create_all()

from . import routes  # importa as rotas depois que o app existe