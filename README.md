# Backend from Scratch - Flask Workshop

Welcome to the **Backend from Scratch** workshop! 🚀  

This project demonstrates a modular Flask backend with:

- JWT authentication
- CRUD APIs for products
- Frontend pages using Fetch API
- Dark-themed styling

---

## 🏗 Project Structure

```

BACKEND-FROM-SCRATCH/
│
├── api/
│   ├── auth.py          # Login blueprint
│   └── product.py       # Product CRUD blueprint
│
├── instance/
│   └── products.db      # SQLite database
│
├── static/
│   └── css/
│       └── style.css    # Dark theme CSS
│
├── templates/
│   ├── index.html       # Home page
│   ├── login.html       # Login page
│   └── products.html    # Products dashboard
│
├── utils/
│   └── jwt_utils.py     # JWT helper functions
│
├── models.py            # SQLAlchemy models
├── app.py               # Main Flask application
├── .env                 # Environment variables
├── requirements.txt     # Python dependencies
└── README.md

````

---

## ⚙️ Setup Instructions

1. **Clone the repository**

```bash
git clone <repo_url>
cd BACKEND-FROM-SCRATCH
````

2. **Create virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables** in `.env`:

```dotenv
SECRET_KEY=supersecretkey
DATABASE_URL=sqlite:///instance/products.db
ADMIN_USER=admin
ADMIN_PASS=admin123
TOKEN_NAME=access_token
```

5. **Run the app**

```bash
python app.py
```

* Access at [http://localhost:5000](http://localhost:5000)

---

## 📚 Workshop Flow

### 1️⃣ Understand the Project Structure

* **Blueprints** for modular routes:

  * `api/auth.py` → handles login & JWT issuance
  * `api/product.py` → handles CRUD for products
* **Models:** `models.py` defines `Product`
* **Templates:** login and products pages
* **Static:** CSS styling (`style.css`)
* **Database:** SQLite at `instance/products.db`

---

### 2️⃣ Login with JWT

* Open `/login` page
* Use credentials from `.env`:

```
Username: admin
Password: admin123
```

* On successful login, a **JWT token** is set in cookie (`TOKEN_NAME`) for authenticated requests.

---

### 3️⃣ Product APIs

| Method | Endpoint           | Description        | Protected? |
| ------ | ------------------ | ------------------ | ---------- |
| GET    | /api/products/     | Get all products   | No         |
| GET    | /api/products/<id> | Get single product | No         |
| POST   | /api/products/     | Create new product | Yes        |
| PUT    | /api/products/<id> | Update product     | Yes        |
| DELETE | /api/products/<id> | Delete product     | Yes        |

> Protected endpoints require **JWT token** in cookie.

---

### 4️⃣ Products Page

* Accessible after login (`/products`)
* Features:

  * List all products
  * Add new product
  * Delete product
* Uses **Fetch API** with `credentials: include` to send JWT cookie automatically

---

### 5️⃣ JWT Utility

* `utils/jwt_utils.py` contains:

  * `create_access_token(user_id)` → generate JWT
  * `jwt_required` decorator → checks JWT in cookie or header, returns **401 Unauthorized** if invalid

---

### 6️⃣ How to Extend

* Add update functionality in the dashboard
* Add search/filter for products
* Add user table for multiple users instead of hardcoded admin
* Protect GET endpoints if desired
* Add Swagger/OpenAPI documentation

---

### 7️⃣ Key Learning Points

* Modular Flask architecture using **Blueprints**
* **SQLAlchemy ORM** and database management
* **JWT authentication** with cookies
* Frontend-backend integration via **Fetch API**
* Error handling and UI feedback
* Dark theme styling for a modern look

---

### 8️⃣ Next Steps (Optional)

* User registration & roles
* Product categories & relations
* Database migrations with **Flask-Migrate**
* Dockerize the app
* Application factory pattern for scalable structure

---

This project gives a **complete end-to-end Flask backend workflow** for students, from login to protected API operations. Enjoy building and experimenting! 🚀
