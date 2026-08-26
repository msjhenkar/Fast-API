# 1. FastAPI and Machine Learning

FastAPI is especially useful when we want to expose an ML model through an API.

For example:

```text
Client
   ↓
POST /predict
   ↓
FastAPI
   ↓
Validate input
   ↓
ML Model
   ↓
Prediction
   ↓
FastAPI
   ↓
JSON Response
```

A client could send:

```json
{
    "age": 45,
    "blood_pressure": 130,
    "cholesterol": 220
}
```

FastAPI could pass this data to an ML model.

The model might return:

```text
High Risk
```

FastAPI could then return:

```json
{
    "prediction": "high risk"
}
```

This is one of the important ways FastAPI can be used in an ML application.

---