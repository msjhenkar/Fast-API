# Chapter 1 — Introduction to FastAPI

## 1. What is an API?

API stands for **Application Programming Interface**.

An API allows two different software applications to communicate with each other.

For example:

```text
Frontend
   ↓
HTTP Request
   ↓
API
   ↓
Backend / Database / ML Model
   ↓
HTTP Response
   ↓
Frontend
```

A frontend application can send a request to an API, and the API can process the request and return a response.

### Example

A client might request:

```text
GET /patients/101
```

The API could return:

```json
{
    "id": 101,
    "name": "John",
    "age": 45
}
```

---

## 2. What is FastAPI?

**FastAPI** is a modern Python web framework used to build APIs.

It allows us to create APIs using Python with relatively little code.

FastAPI is commonly used for:

* REST APIs
* Backend services
* Microservices
* Machine Learning APIs
* Data processing services
* Connecting frontend applications with backend systems

---

## 3. Why FastAPI?

FastAPI has several important advantages.

### High Performance

FastAPI is designed for high-performance API development.

It is built on top of technologies such as:

* Starlette — web framework functionality
* Pydantic — data validation and serialization

### Automatic Validation

FastAPI can automatically validate incoming request data using Python type hints and Pydantic models.

### Automatic Documentation

FastAPI automatically generates interactive API documentation.

For a running application, documentation is available at:

```text
http://127.0.0.1:8000/docs
```

### Python Type Hints

FastAPI makes heavy use of Python type hints.

For example:

```python
def get_patient(patient_id: int):
    ...
```

Here, `patient_id` is expected to be an integer.

---

