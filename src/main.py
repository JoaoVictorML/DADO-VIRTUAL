
import os

from flask import Flask, jsonify, render_template
import random

base_dir = os.path.abspath(os.path.dirname(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, 'templates'),
    static_folder=os.path.join(base_dir, 'static')
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/sortear")
def sortear():
    numero = random.randint(1, 6)
    html = render_template(f"face{numero}.html")
    return jsonify(numero=numero, html=html)

if __name__ == "__main__":
    app.run(debug=True)
