from flask import request, redirect, url_for, Blueprint
from models.venta_model import Venta
from models.cliente_model import Cliente
from models.producto_model import Producto
import views.venta_view as venta_view

venta_bp = Blueprint('venta', __name__, url_prefix="/ventas")

@venta_bp.route("/")
def index():
    ventas = Venta.get_all()
    return venta_view.list(ventas)

@venta_bp.route("/create", methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        cliente_id = request.form['cliente_id']
        producto_id = request.form['producto_id']
        cantidad = int(request.form['cantidad'])
        producto = Producto.get_by_id(producto_id)
        total = producto.precio * cantidad
        nueva_venta = Venta(cliente_id, producto_id, cantidad, total)
        nueva_venta.save()
        return redirect(url_for('venta.index'))
    clientes = Cliente.get_all()
    productos = Producto.get_all()
    return venta_view.create(clientes, productos)