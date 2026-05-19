import os
from flask import Flask
from database import db
from controllers.usuario_controller import usuario_bp
from controllers.cliente_controller import cliente_bp
from controllers.producto_controller import producto_bp
from controllers.venta_controller import venta_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///ventas.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(usuario_bp)
app.register_blueprint(cliente_bp)
app.register_blueprint(producto_bp)
app.register_blueprint(venta_bp)

@app.route("/")
def home():
    return "<h1>Sistema de Ventas - Home</h1><p>Usa la barra de navegación para moverte.</p>"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)