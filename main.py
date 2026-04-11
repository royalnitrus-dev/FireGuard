from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_user, login_required
from models import Tst
import requests
from db import db
from waitress import serve

app = Flask(__name__)
app.secret_key = "FireGuard-TYC"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///fireguard.db"
db.init_app(app)
lm = LoginManager(app)
SECRET_KEY = "FireGuard-SECRETAPI"

# ERROR HANDLER
@app.errorhandler(404)
def not_found():
    return render_template("error.html", code=404, title="Página Não Encontrada", description="A página que você está tentando acessar está indisponível")

@app.errorhandler(500)
def not_found():
    return render_template("error.html", code=500, title="Falha no Servidor", description="Houve uma falha interna no servidor principal. Reporte aos desenvolvedores.")


# ROTA INICIAL
@app.route("/", methods=["GET"])
def home():
    try:
        return render_template("home.html")
    
    except Exception as e:
        return render_template("error.html", code=0, title="title", description="erro")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        app.run()
