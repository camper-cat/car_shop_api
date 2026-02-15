from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Car

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")



@main.route("/add", methods=["GET", "POST"])
def add_car():
    if request.method == "POST":
        brand = request.form["brand"]
        model = request.form["model"]
        year = request.form["year"]
        engine_volume = request.form["engine_volume"]
        price = request.form["price"]

        new_car = Car(
            brand=brand,
            model=model,
            year=int(year),
            engine_volume=float(engine_volume),
            price=float(price)
        )

        from app import db
        db.session.add(new_car)
        db.session.commit()

        return redirect(url_for("main.home"))

    return render_template("add_car.html")
