from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Product(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), default='General')
    price    = db.Column(db.Float, default=0.0)
    stock    = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            'id':       self.id,
            'name':     self.name,
            'category': self.category,
            'price':    self.price,
            'stock':    self.stock
        }