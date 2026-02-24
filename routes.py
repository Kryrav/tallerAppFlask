from app import app
from flask import render_template
@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html',subtitle='Taller en Grupo (N° 11)!')

@app.route('/name/<valor>')
def name(valor):
    return f'Hello, {valor}!'

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')