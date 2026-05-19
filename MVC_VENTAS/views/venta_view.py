from flask import render_template

def list(ventas):
    return render_template('venta/index.html', ventas=ventas)

def create(clientes, productos):
    return render_template('venta/create.html', clientes=clientes, productos=productos)