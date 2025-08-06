# 📦 Expense Tracker API

A lightweight, backend REST API built with Python to manage and track daily expenses. This project is designed for use with a frontend UI (like Streamlit) and can serve as a personal or team expense management tool.

---

## 🚀 Features

- Add, update, and fetch expenses by date
- SQLite-based data storage
- Modular code structure for database and logging
- Easily extendable for more endpoints or database support

---

## 🏗️ Project Structure

```
backend/
│
├── server.py            # FastAPI server defining expense-related routes
├── db_helper.py         # SQLite helper functions for CRUD operations
├── logging_setup.py     # Logging configuration setup
├── backend.iml          # IDE-specific project metadata
```

---

## ⚙️ Installation

1. **Clone the repository**:

```bash
git clone https://github.com/your-username/expense-tracker-backend.git
cd expense-tracker-backend
```

2. **Create and activate virtual environment**:

```bash
python3 -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

> 💡 If you don’t have a `requirements.txt` yet, you can generate it:
> ```bash
> pip freeze > requirements.txt
> ```

---

## ▶️ Running the Server

```bash
uvicorn server:app --reload
```

- The server will run at: `http://127.0.0.1:8000`
- Interactive API docs available at: `http://127.0.0.1:8000/docs`

---

## 📡 API Endpoints

### `GET /expenses/{expense_date}`

Fetch all expenses for a specific date.

**Example**:  
`GET /expenses/2025-08-06`

---

### `POST /expenses/{expense_date}`

Add or update expenses for a given date.

**Request Body (JSON)**:
```json
[
  {
    "amount": 150.75,
    "category": "Food",
    "notes": "Dinner at restaurant"
  },
  {
    "amount": 45.00,
    "category": "Transport",
    "notes": "Taxi ride"
  }
]
```

---

## 🧪 Testing

You can test the API using:
- [Swagger UI](http://127.0.0.1:8000/docs)
- Postman
- Curl / Python `requests` module

---

## 📝 TODOs / Improvements

- Add user authentication
- Support expense categories with metadata
- Export expenses to CSV or PDF
- Deploy on cloud (Render, AWS, etc.)

---

## 🤝 Contribution

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

This project is licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0).

---

## ✍️ Author

- Krishna Kumar
