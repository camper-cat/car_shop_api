from app import db

class Car(db.Model):
    __tablename__ = "cars"
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    engine_volume = db.Column(db.Numeric(3,1), nullable=False)
    price = db.Column(db.Numeric(10,2), nullable=False)
