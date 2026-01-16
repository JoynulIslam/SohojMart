# 🛒 SohojMart – E-commerce Backend (Django REST API)

SohojMart is a **production-level E-commerce backend API** built using **Django** and **Django REST Framework (DRF)**. The project is designed following real-world standards with a clean architecture, secure authentication, optimized database queries, and full API documentation support.

This backend can be easily connected with **React / Next.js** or any modern frontend.

---

## 🚀 Key Features

### 🔐 Authentication & Users

- JWT Authentication (Login, Register, Refresh)
- User management with roles (Admin / Customer)
- Secure permission handling

### 📦 Product Module

- Category-wise product management
- Product CRUD (Admin only)
- Multiple product images (media upload supported)
- Optimized queries using `select_related` & `prefetch_related`

### ⭐ Review & Rating

- Product-based reviews (nested routing)
- One review per user per product
- Average rating support

### 🛒 Order System

- Cart-based order creation
- Order items management
- Order status flow:

  - Pending
  - Paid
  - Shipped
  - Delivered

### 📄 API Documentation

- Swagger / OpenAPI documentation
- JWT token authorization support inside Swagger UI

### 🖼 Media Handling

- Product image upload
- Proper MEDIA configuration for development & production

---

## 🛠 Tech Stack

- **Backend:** Django, Django REST Framework
- **Authentication:** JWT (SimpleJWT / Djoser)
- **Database:** SQLite (Development), PostgreSQL (Production ready)
- **API Docs:** drf-yasg (Swagger)

---

## 📂 Project Structure

```text
SohojMart/
│── api/            # API router & versioning
│── users/          # Authentication & user management
│── product/        # Product, category, image, review
│── order/          # Cart & order management
│── fixtures/       # Sample data
│── media/          # Uploaded media files
│── sohojMart/      # Project settings
│── manage.py
│── requirements.txt
│── db.sqlite3
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/sohojMart.git
cd sohojMart
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Environment Variables

Create a `.env` file in the root directory and add the following:

```ini
SECRET_KEY=your_secret_key
DEBUG=True
DATABASE_URL=your_database_url
ALLOWED_HOSTS=*
EMAIL_HOST=your_email_host
```

### 5️⃣ Run migrations

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6️⃣ Start development server

```bash
python manage.py runserver
```

---

## 📑 API Documentation (Swagger)

After running the server, open:

```
http://127.0.0.1:8000/swagger/
```

### 🔐 JWT Authorization in Swagger

Click **Authorize** and enter:

```
JWT <your_access_token>
```

---

## 🔐 Permissions Overview

| Role     | Access Level                     |
| -------- | -------------------------------- |
| Admin    | Full CRUD access                 |
| Customer | Browse products, reviews, orders |

---

## 🧪 Performance & Best Practices

- Optimized ORM queries
- Clean separation of apps
- Secure serializer context handling
- Swagger-safe schema generation

---

## 📦 Deployment Ready

- Environment-based settings
- Static & media file handling
- Compatible with cloud platforms

---

## 🎯 Project Goal

> To build a **secure, scalable, and real-world E-commerce backend** using Django REST Framework following industry best practices.

---

## 👨‍💻 Author

**Joynul Islam**
Backend Developer (Django / DRF)

---

## 📜 License

This project is licensed under the **MIT License**.
