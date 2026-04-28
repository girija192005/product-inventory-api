from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from models import db, Product

app = Flask(__name__, static_folder='static', static_url_path='')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

with app.app_context():
    db.create_all()

# ── GET all products ──
@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

# ── GET single product ──
@app.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict())

# ── POST add product ──
@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({'error': 'Product name is required'}), 400
    product = Product(
        name=data['name'],
        category=data.get('category', 'General'),
        price=data.get('price', 0.0),
        stock=data.get('stock', 0)
    )
    db.session.add(product)
    db.session.commit()
    return jsonify(product.to_dict()), 201

# ── PUT update product ──
@app.route('/api/products/<int:id>', methods=['PUT'])
def update_product(id):
    product = Product.query.get_or_404(id)
    data = request.get_json()
    product.name     = data.get('name', product.name)
    product.category = data.get('category', product.category)
    product.price    = data.get('price', product.price)
    product.stock    = data.get('stock', product.stock)
    db.session.commit()
    return jsonify(product.to_dict())

# ── DELETE product ──
@app.route('/api/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': f'Product "{product.name}" deleted successfully'})

# ── Serve frontend ──
@app.route('/')
def index():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)