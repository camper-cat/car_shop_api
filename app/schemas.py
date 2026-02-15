from app import ma
from app.models import Car

class CarSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Car
        load_instance = True

car_schema = CarSchema()
cars_schema = CarSchema(many=True)
