# AgriMesh – Farmer Portal

A beginner-friendly farmer registration, login and agricultural product management web application.

## Technology
- Frontend: HTML5, CSS3, Jinja templates
- Backend: Python Flask
- Database: MySQL

## Features
- Farmer registration with unique User ID and password
- Secure password hashing (passwords are not stored as plain text)
- Login and logout using a session
- Farmer profile and land area in gunthas
- Add multiple crop/resource records
- Auto-generated Item ID for every product
- Planting date, expected harvest date, quantity and unit
- View all products added by the logged-in farmer
- Delete a product record

## Setup (Windows)

1. Install Python and MySQL.
2. Open MySQL Workbench or the MySQL command line.
3. Run the complete `schema.sql` file to create the `agrimesh` database and tables.
4. Open `app.py` and replace `YOUR_MYSQL_PASSWORD` with your MySQL root password. If your MySQL username is different, update `DB_CONFIG`.
5. Open Command Prompt in this project folder and run:

   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   pip install -r requirements.txt
   python app.py
   ```

6. Open the local address shown in the terminal (usually http://127.0.0.1:5000).

## How to use
1. Choose **Register** and create a farmer account.
2. Log in using the User ID and password.
3. The dashboard displays your profile and all your products.
4. Select **Add Product** to enter another crop/resource.
5. Repeat whenever you have another product to record.
6. Use the delete option to remove an incorrect product entry.

## Important notes
- `product_id` is generated automatically by MySQL and acts as the Item ID.
- One farmer can have many products. Each product is linked to its farmer through `farmer_id`.
- For a real deployment, set a strong random `app.secret_key`, use environment variables for database credentials, turn off Flask debug mode, and enable HTTPS.
- This starter version covers farmer accounts and product availability. Villager requirements and barter requests can be added as the next AgriMesh modules.
