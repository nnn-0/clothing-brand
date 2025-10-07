from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
import os
import razorpay
import paypalrestsdk

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ptsquad.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.String(500), nullable=False)
    is_new = db.Column(db.Boolean, default=False)
    is_top_selling = db.Column(db.Boolean, default=False)
    stock = db.Column(db.Integer, default=0)
    sizes = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'category': self.category,
            'image_url': self.image_url,
            'is_new': self.is_new,
            'is_top_selling': self.is_top_selling,
            'stock': self.stock,
            'sizes': self.sizes.split(',') if self.sizes else [],
            'created_at': self.created_at.isoformat()
        }

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(200), nullable=False)
    customer_email = db.Column(db.String(200), nullable=False)
    customer_phone = db.Column(db.String(20), nullable=False)
    shipping_address = db.Column(db.Text, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)
    payment_status = db.Column(db.String(50), default='pending')
    order_status = db.Column(db.String(50), default='processing')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    size = db.Column(db.String(10))
    price = db.Column(db.Float, nullable=False)
    product = db.relationship('Product', backref='order_items')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shop')
def shop():
    return render_template('shop.html')

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    return render_template('product.html')

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/returns')
def returns():
    return render_template('returns.html')

@app.route('/admin')
def admin_dashboard():
    return render_template('admin.html')

@app.route('/admin/products')
def admin_products():
    products = Product.query.all()
    return render_template('admin_products.html', products=products)

@app.route('/admin/orders')
def admin_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin_orders.html', orders=orders)

@app.route('/api/admin/products', methods=['POST'])
def add_product():
    data = request.json
    product = Product(
        name=data['name'],
        description=data['description'],
        price=float(data['price']),
        category=data['category'],
        image_url=data['image_url'],
        is_new=data.get('is_new', False),
        is_top_selling=data.get('is_top_selling', False),
        stock=int(data.get('stock', 0)),
        sizes=data.get('sizes', '')
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({'status': 'success', 'product_id': product.id})

@app.route('/api/admin/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.json
    
    product.name = data.get('name', product.name)
    product.description = data.get('description', product.description)
    product.price = float(data.get('price', product.price))
    product.category = data.get('category', product.category)
    product.image_url = data.get('image_url', product.image_url)
    product.is_new = data.get('is_new', product.is_new)
    product.is_top_selling = data.get('is_top_selling', product.is_top_selling)
    product.stock = int(data.get('stock', product.stock))
    product.sizes = data.get('sizes', product.sizes)
    
    db.session.commit()
    return jsonify({'status': 'success'})

@app.route('/api/admin/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'status': 'success'})

@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    search = request.args.get('search')
    new_only = request.args.get('new')
    top_selling_only = request.args.get('top_selling')
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    if search:
        query = query.filter(Product.name.contains(search))
    if new_only:
        query = query.filter_by(is_new=True)
    if top_selling_only:
        query = query.filter_by(is_top_selling=True)
    
    products = query.all()
    return jsonify([product.to_dict() for product in products])

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@app.route('/api/orders', methods=['GET'])
def get_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return jsonify([{
        'id': order.id,
        'customer_name': order.customer_name,
        'total_amount': order.total_amount,
        'payment_status': order.payment_status,
        'order_status': order.order_status,
        'created_at': order.created_at.isoformat()
    } for order in orders])

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    
    order = Order(
        customer_name=data['customer_name'],
        customer_email=data['customer_email'],
        customer_phone=data['customer_phone'],
        shipping_address=data['shipping_address'],
        total_amount=data['total_amount'],
        payment_method=data['payment_method']
    )
    
    db.session.add(order)
    
    for item in data['items']:
        order_item = OrderItem(
            order=order,
            product_id=item['product_id'],
            quantity=item['quantity'],
            size=item.get('size'),
            price=item['price']
        )
        db.session.add(order_item)
    
    db.session.commit()
    
    return jsonify({'order_id': order.id, 'status': 'success'})

@app.route('/api/razorpay/create-order', methods=['POST'])
def create_razorpay_order():
    data = request.json
    amount = int(data['amount'] * 100)
    
    return jsonify({
        'amount': amount,
        'currency': 'INR'
    })

@app.route('/api/paypal/create-payment', methods=['POST'])
def create_paypal_payment():
    data = request.json
    
    return jsonify({
        'amount': data['amount'],
        'currency': 'USD'
    })

def init_db():
    with app.app_context():
        db.create_all()
        
        if Product.query.count() == 0:
            sample_products = [
                Product(
                    name='Premium Black Hoodie',
                    description='Luxury cotton blend hoodie with embroidered logo. Perfect for casual elegance.',
                    price=12999,
                    category='Hoodies',
                    image_url='https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=800',
                    is_new=True,
                    is_top_selling=True,
                    stock=50,
                    sizes='S,M,L,XL,XXL'
                ),
                Product(
                    name='Classic Black T-Shirt',
                    description='Premium cotton t-shirt with minimalist design. Essential wardrobe piece.',
                    price=4999,
                    category='T-Shirts',
                    image_url='https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=800',
                    is_new=False,
                    is_top_selling=True,
                    stock=100,
                    sizes='S,M,L,XL,XXL'
                ),
                Product(
                    name='Designer Black Jacket',
                    description='Statement piece with premium materials and exceptional craftsmanship.',
                    price=24999,
                    category='Jackets',
                    image_url='https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800',
                    is_new=True,
                    is_top_selling=False,
                    stock=25,
                    sizes='S,M,L,XL'
                ),
                Product(
                    name='Elite Black Joggers',
                    description='Comfort meets luxury in these premium joggers with tailored fit.',
                    price=8999,
                    category='Bottoms',
                    image_url='https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=800',
                    is_new=True,
                    is_top_selling=True,
                    stock=75,
                    sizes='S,M,L,XL,XXL'
                ),
                Product(
                    name='Signature Black Sweatshirt',
                    description='Heavy-weight sweatshirt with distinctive branding and superior quality.',
                    price=9999,
                    category='Sweatshirts',
                    image_url='https://images.unsplash.com/photo-1578587018452-892bacefd3f2?w=800',
                    is_new=False,
                    is_top_selling=True,
                    stock=60,
                    sizes='S,M,L,XL,XXL'
                ),
                Product(
                    name='Luxury Black Polo',
                    description='Refined polo shirt crafted from premium pique cotton.',
                    price=6999,
                    category='Polo',
                    image_url='https://images.unsplash.com/photo-1586363104862-3a5e2ab60d99?w=800',
                    is_new=True,
                    is_top_selling=False,
                    stock=40,
                    sizes='S,M,L,XL'
                ),
            ]
            
            for product in sample_products:
                db.session.add(product)
            
            db.session.commit()
            print('Database initialized with sample products!')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
