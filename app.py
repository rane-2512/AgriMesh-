from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from mysql.connector import Error
from functools import wraps
from datetime import date

app = Flask(__name__)
app.secret_key = "change-this-to-a-long-random-secret-key"

# Update these values to match your local MySQL setup.
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "agrimesh"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "farmer_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view

@app.route("/")
def home():
    if "farmer_id" in session:
        return redirect(url_for("dashboard"))
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user_id = request.form.get("user_id", "").strip()
        password = request.form.get("password", "")
        name = request.form.get("name", "").strip()
        mobile = request.form.get("mobile", "").strip()
        village = request.form.get("village", "").strip()
        location = request.form.get("location", "").strip()
        land_guntas = request.form.get("land_guntas", "").strip()

        if not all([user_id, password, name, mobile, village, location, land_guntas]):
            flash("Please complete all fields.", "danger")
            return render_template("register.html")

        if not mobile.isdigit() or len(mobile) != 10:
            flash("Enter a valid 10-digit mobile number.", "danger")
            return render_template("register.html")

        try:
            land_guntas = float(land_guntas)
            if land_guntas < 0:
                raise ValueError
        except ValueError:
            flash("Land area must be a valid non-negative number.", "danger")
            return render_template("register.html")

        connection = get_db_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                """INSERT INTO farmers
                   (user_id, password_hash, name, mobile, village, location, land_guntas)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (user_id, generate_password_hash(password), name, mobile,
                 village, location, land_guntas)
            )
            connection.commit()
            flash("Registration successful. You can now log in.", "success")
            return redirect(url_for("login"))
        except mysql.connector.IntegrityError:
            flash("That User ID is already registered. Please choose another.", "danger")
        finally:
            cursor.close()
            connection.close()

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_id = request.form.get("user_id", "").strip()
        password = request.form.get("password", "")

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM farmers WHERE user_id = %s", (user_id,))
        farmer = cursor.fetchone()
        cursor.close()
        connection.close()

        if farmer and check_password_hash(farmer["password_hash"], password):
            session.clear()
            session["farmer_id"] = farmer["farmer_id"]
            session["farmer_name"] = farmer["name"]
            return redirect(url_for("dashboard"))

        flash("Incorrect User ID or password.", "danger")

    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM farmers WHERE farmer_id = %s", (session["farmer_id"],))
    farmer = cursor.fetchone()
    cursor.execute(
        "SELECT * FROM products WHERE farmer_id = %s ORDER BY created_at DESC",
        (session["farmer_id"],)
    )
    products = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template("dashboard.html", farmer=farmer, products=products)

@app.route("/products/add", methods=["GET", "POST"])
@login_required
def add_product():
    if request.method == "POST":
        item_name = request.form.get("item_name", "").strip()
        item_type = request.form.get("item_type", "").strip()
        planting_date = request.form.get("planting_date", "")
        harvest_date = request.form.get("harvest_date", "")
        quantity = request.form.get("quantity", "").strip()
        unit = request.form.get("unit", "").strip()
        description = request.form.get("description", "").strip()

        if not all([item_name, item_type, planting_date, harvest_date, quantity, unit]):
            flash("Please complete all required product fields.", "danger")
            return render_template("add_product.html", today=date.today().isoformat())

        try:
            quantity = float(quantity)
            if quantity <= 0:
                raise ValueError
            if harvest_date < planting_date:
                flash("Expected harvest date cannot be before planting date.", "danger")
                return render_template("add_product.html", today=date.today().isoformat())
        except ValueError:
            flash("Enter a valid quantity greater than zero.", "danger")
            return render_template("add_product.html", today=date.today().isoformat())

        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO products
               (farmer_id, item_name, item_type, planting_date, harvest_date,
                quantity, unit, description)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            (session["farmer_id"], item_name, item_type, planting_date,
             harvest_date, quantity, unit, description)
        )
        connection.commit()
        cursor.close()
        connection.close()
        flash("Product added successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_product.html", today=date.today().isoformat())

@app.route("/products/<int:product_id>/delete", methods=["POST"])
@login_required
def delete_product(product_id):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM products WHERE product_id = %s AND farmer_id = %s",
        (product_id, session["farmer_id"])
    )
    connection.commit()
    cursor.close()
    connection.close()
    flash("Product deleted.", "success")
    return redirect(url_for("dashboard"))

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
