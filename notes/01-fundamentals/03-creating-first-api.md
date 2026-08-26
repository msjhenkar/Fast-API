# 1. Creating Our First FastAPI Application

Create a project folder:

```text
fastapi-learning/
```

Inside it, create:

```text
main.py
```

Add:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get    ("/")
def hello():
    return {"message": "Hello FastAPI"}
```

---

# 2. Understanding the Code

## Import FastAPI

```python
from fastapi import FastAPI
```

This imports the `FastAPI` class from the FastAPI package.



## Create the Application

```python
app = FastAPI()
```
This creates the FastAPI application object.

The variable `app` represents our API application.

We will use this object to define our API routes.

## Create an API Route

```python
@app.get("/")
```

This is a **decorator**.

It tells FastAPI:

> When a client sends a GET request to `/`, execute the function below.

The `/` represents the root URL.

---

## Create the Function

```python
def hello():
    return {"message": "Hello FastAPI"}
```

When the `/` endpoint is requested, FastAPI executes the `hello()` function.

The function returns a Python dictionary:

```python
{"message": "Hello FastAPI"}
```

FastAPI converts this into a JSON response.

The client receives:

```json
{
    "message": "Hello FastAPI"
}
```

---

# 3. Understanding the Complete Flow

The following code:

```python
@app.get("/")
def hello():
    return {"message": "Hello FastAPI"}
```

can be understood as:

```text
Client
   ↓
GET /
   ↓
FastAPI
   ↓
hello()
   ↓
{"message": "Hello FastAPI"}
   ↓
JSON Response
   ↓
Client
```

In simple terms:

**GET `/` → execute `hello()` → return JSON**

---

# 4. Running the FastAPI Application

FastAPI itself does not directly run the application as a server.

We commonly use **Uvicorn** as the ASGI server.

Run:

```bash
python -m uvicorn main:app --reload
```

---

## Understanding `main:app`

The command contains:

```text
main:app
```

It means:

```text
main → main.py

app → FastAPI application object inside main.py
```

So if our file contains:

```python
app = FastAPI()
```

Uvicorn knows that `app` is the application it needs to run.

---

## What does `--reload` do?

```bash
--reload
```

tells Uvicorn to automatically reload the application when the source code changes.

This is useful during development.

---

# 5. Opening the API

After starting the server, Uvicorn will normally display something similar to:

```text
Uvicorn running on http://127.0.0.1:8000
```

Open:

```text
http://127.0.0.1:8000
```

You should receive:

```json
{
    "message": "Hello FastAPI"
}
```

---

# 6. Creating Multiple Routes

We can create multiple endpoints in the same application.

Example:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"message": "Welcome to my API"}


@app.get("/about")
def about():
    return {"message": "This API was created while learning FastAPI"}


@app.get("/contact")
def contact():
    return {"email": "example@gmail.com"}
```

Now our API has three endpoints:

| Method | Endpoint   | Purpose             |
| ------ | ---------- | ------------------- |
| GET    | `/`        | Welcome message     |
| GET    | `/about`   | About information   |
| GET    | `/contact` | Contact information |

---

# 7. Important Concepts

At this stage, remember these three concepts:

### FastAPI

```python
app = FastAPI()
```

Creates the FastAPI application.

### Route

```python
@app.get("/")
```

Defines an API endpoint.

### Function

```python
def hello():
```

Defines what should happen when that endpoint is called.

Together:

```python
@app.get("/")
def hello():
    return {"message": "Hello FastAPI"}
```

means:

> When a GET request is made to `/`, execute `hello()` and return the result.

---




# 9. Practice Exercise

Create an API with these three endpoints:

### Endpoint 1

```text
GET /
```

Return:

```json
{
    "message": "Welcome to my API"
}
```

### Endpoint 2

```text
GET /about
```

Return information about your API.

### Endpoint 3

```text
GET /contact
```

Return an email address.

Run the application and test all three endpoints in your browser.

---

# 14. Key Takeaways

* API stands for **Application Programming Interface**.
* An API allows different software applications to communicate.
* FastAPI is a Python framework for building APIs.
* `FastAPI()` creates the application.
* `@app.get()` defines a GET endpoint.
* A Python function defines what happens when an endpoint is called.
* FastAPI can return Python dictionaries as JSON responses.
* Uvicorn is commonly used to run FastAPI applications.
* `main:app` means the `app` object inside `main.py`.
* `--reload` automatically reloads the server during development.
* FastAPI can be used to expose Machine Learning models through APIs.

---

# 15. What We Learn Next

In the next chapter, we will learn **HTTP methods**.

The most important methods are:

```text
GET
POST
PUT
DELETE
```

We will understand why they are different and then use them to build a small patient API.

---

## Chapter Progress

```text
[✓] What is FastAPI?
[ ] HTTP Methods
[ ] Path Parameters
[ ] Query Parameters
[ ] Request Body
[ ] Pydantic Models
[ ] Response Models
[ ] CRUD
```
