from fastapi import FastAPI
app=FastAPI()
@app.get("/")

def home():
    return {"message": "Welcome to my first FastAPI application"}

# About API
@app.get("/about")
def about():
    return {
        "name": "Aditya",
        "department": "Computer Science",
        "goal": "DevOps Engineer"
    }

# Health Check API
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "DevOps Practice API"
    }

# User API
@app.get("/user")
def user():
    return {
        "id": 1,
        "name": "Aditya",
        "skill": "Python"
    }

