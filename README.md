# FastAPI CRUD Example 🚀

A simple CRUD (Create, Read, Update, Delete) application built with **FastAPI**.  
This project demonstrates how to use **FastAPI**, **Pydantic**, and **HTTPException** for building REST APIs.

---

## 📌 Features
- `POST /items` → Create an item
- `GET /items/{item_id}` → Get an item by ID
- `PUT /items/{item_id}` → Update an item by ID
- `DELETE /items/{item_id}` → Delete an item by ID
- Error handling with `HTTPException`

---

![imag](imag/test_imag.png)

Sample Images

## 🛠️ Requirements
- Python 3.9+
- FastAPI
- Uvicorn

Install dependencies:
```bash
pip install fastapi uvicorn


▶️ Run the Project

    Start the server with:

    uvicorn main:app --reload

