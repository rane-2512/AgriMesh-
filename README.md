# 🌱 AgriMesh – Smart Village Resource Management System

AgriMesh is a web-based Smart Village Resource Management System designed to connect farmers and villagers. It aims to manage agricultural resources, identify local requirements, and encourage resource sharing through a barter-based exchange system.

## 🎯 Objectives

- Connect farmers and villagers on a common platform.
- Manage available agricultural resources.
- Maintain records of resource requirements.
- Support resource exchange through a barter system.
- Reduce agricultural wastage and improve local resource utilization.

## 🛠️ Technology Stack

- **Frontend:** HTML5, CSS3, Jinja Templates
- **Backend:** Python Flask
- **Database:** MySQL

## 📌 Implemented Features – Farmer Portal

- Farmer registration with unique User ID and password.
- Login and logout functionality.
- Password hashing for secure password storage.
- Farmer profile management.
- Land area management in gunthas.
- Add multiple agricultural products.
- Automatic Item ID generation.
- Record planting date and expected harvest date.
- Manage product quantity and unit.
- View and delete product records.

## 📂 Project Structure

```text
AgriMesh-Farmer-Portal/
│
├── app.py
├── schema.sql
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    └── add_product.html
```

## 🚀 Setup and Installation

1. Install Python and MySQL.
2. Clone the repository.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Execute the `schema.sql` file in MySQL Workbench.
7. Configure your MySQL database credentials in `app.py`.
8. Run the application:

```bash
python app.py
```

9. Open `http://127.0.0.1:5000` in your browser.

## 📌 Planned Modules

### Module 1: User and Farmer Management
- Farmer and villager registration.
- User profiles and village details.
- Admin user management.

### Module 2: Agricultural Resource and Requirement Management
- Add available crops and resources.
- Maintain resource quantities.
- Add and manage village requirements.

### Module 3: Barter and Exchange Management
- View available resources for exchange.
- Send exchange requests.
- Accept or reject exchange requests.
- Track exchange status.

## 🌍 Expected Outcome

AgriMesh aims to provide a digital platform that improves communication between farmers and villagers, encourages resource sharing, reduces wastage, and supports village self-sufficiency.

## 🔮 Future Scope

- Weather-based crop suggestions.
- Soil fertility analysis.
- Village demand forecasting.
- Smart crop planning.
- Advanced analytics dashboard.

## 📌 Project Status

The Farmer Portal module is implemented. Additional resource requirement and barter exchange modules are planned for future development.

---

**AgriMesh – Connecting Villages, Sharing Resources. 🌱**

