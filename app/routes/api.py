from flask import Blueprint, request, jsonify
from app.models import Car
from app import db
from app.schemas import car_schema, cars_schema

api = Blueprint("api", __name__, url_prefix="/api")


# GET all cars
@api.route("/cars", methods=["GET"])
def get_cars():
    cars = Car.query.all()
    return cars_schema.jsonify(cars)


# GET single car
@api.route("/cars/<int:id>", methods=["GET"])
def get_car(id):
    car = Car.query.get_or_404(id)
    return car_schema.jsonify(car)


# POST create car
@api.route("/cars", methods=["POST"])
def create_car():
    data = request.get_json()

    new_car = Car(
        brand=data["brand"],
        model=data["model"],
        year=data["year"],
        engine_volume=data["engine_volume"],
        price=data["price"]
    )

    db.session.add(new_car)
    db.session.commit()

    return car_schema.jsonify(new_car), 201


# PUT update car
@api.route("/cars/<int:id>", methods=["PUT"])
def update_car(id):
    car = Car.query.get_or_404(id)
    data = request.get_json()

    car.brand = data["brand"]
    car.model = data["model"]
    car.year = data["year"]
    car.engine_volume = data["engine_volume"]
    car.price = data["price"]

    db.session.commit()

    return car_schema.jsonify(car)


# DELETE car
@api.route("/cars/<int:id>", methods=["DELETE"])
def delete_car(id):
    car = Car.query.get_or_404(id)

    db.session.delete(car)
    db.session.commit()

    return jsonify({"message": "Car deleted"})
