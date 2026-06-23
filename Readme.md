# 💰 Salary Predictor

A full-stack Machine Learning application that predicts salary based on years of experience using a custom Linear Regression model trained with Gradient Descent.

## 🚀 Overview

This project was built to apply the concepts learned from Andrew Ng's Machine Learning Specialization.

Instead of using Scikit-Learn, the Linear Regression algorithm and Gradient Descent optimization were implemented from scratch in Python.

The application consists of:

- React Frontend
- Express.js Backend
- FastAPI AI Service
- Custom Linear Regression Model

## 🏗️ Architecture

Frontend (React)
        ↓
Backend API (Express.js)
        ↓
AI Service (FastAPI)
        ↓
Linear Regression Model
        ↓
Salary Prediction

## 🛠️ Tech Stack

### Frontend
- React
- Axios
- CSS

### Backend
- Node.js
- Express.js

### AI Service
- FastAPI
- Pydantic
- Python

### Machine Learning
- Linear Regression
- Gradient Descent
- Cost Function Optimization

## 📂 Project Structure

salary-predictor/
│
├── frontend/
│   ├── src/
│   └── package.json
│
├── backend/
│   ├── server.js
│   └── package.json
│
├── ai_services/
│   └── salary_predictionmodel.py
│
├── README.md
└── .gitignore

## ⚙️ Features

- Predict salary based on years of experience
- Custom implementation of Linear Regression
- Custom implementation of Gradient Descent
- REST API communication
- FastAPI ML microservice
- Full-stack architecture

## 🧠 Machine Learning Workflow

1. Training dataset contains experience and salary values.
2. Gradient Descent learns optimal values of:
   - Weight (w)
   - Bias (b)
3. Model learns the relationship:

Salary = w × Experience + b

4. User enters experience.
5. Prediction is returned through the API.

## 📸 Screenshot

![alt text](image.png)

## 🎯 Learning Outcomes

Through this project I learned:

- State management in React
- API integration using Axios
- Backend development with Express.js
- Building ML APIs with FastAPI
- Implementing Linear Regression from scratch
- Implementing Gradient Descent from scratch
- Connecting a Machine Learning model with a full-stack application

## 🔮 Future Improvements

- Multiple Linear Regression
- Model performance metrics (MSE, RMSE)
- Data visualization charts
- Database integration
- User authentication
- Model training on larger datasets

## ▶️ Run Locally

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Backend

```bash
cd backend
npm install
nodemon server.js
```

### AI Service

```bash
cd ai_services
pip install fastapi uvicorn pydantic

uvicorn salary_predictionmodel:app --reload --port 5001
```

## 👨‍💻 Author

Monish Pandian

Built while learning Machine Learning and Full-Stack Development.