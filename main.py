from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, validator
from typing import List, Union
import re

# Initialize FastAPI app
app = FastAPI(
    title="Multi-Purpose API",
    description="A FastAPI application with Multiplication, Calculator, and User Registration endpoints",
    version="1.0.0"
)

# In-memory storage for users (for bonus requirement)
registered_users = []

# =============================================================================
# 1. MULTIPLICATION API
# =============================================================================

class MultiplicationRequest(BaseModel):
    a: int
    b: int

class MultiplicationResponse(BaseModel):
    result: int
    operation: str
    a: int
    b: int

@app.post("/multiply", response_model=MultiplicationResponse)
async def multiply_numbers(request: MultiplicationRequest):
    """
    Multiply two integers and return the result.
    Validates that both inputs are integers.
    """
    result = request.a * request.b
    return MultiplicationResponse(
        result=result,
        operation="multiplication",
        a=request.a,
        b=request.b
    )

# =============================================================================
# 2. SIMPLE CALCULATOR API
# =============================================================================

class CalculatorRequest(BaseModel):
    a: float
    b: float
    operation: str
    
    @validator('operation')
    def validate_operation(cls, v):
        allowed_operations = ['add', 'subtract', 'multiply', 'divide']
        if v not in allowed_operations:
            raise ValueError(f'Operation must be one of: {", ".join(allowed_operations)}')
        return v

class CalculatorResponse(BaseModel):
    result: float
    operation: str
    a: float
    b: float

@app.post("/calculator", response_model=CalculatorResponse)
async def calculate(request: CalculatorRequest):
    """
    Perform basic arithmetic operations: addition, subtraction, multiplication, and division.
    Handles division by zero gracefully.
    """
    a, b, operation = request.a, request.b, request.operation
    
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            raise HTTPException(
                status_code=400,
                detail="Division by zero is not allowed. Please provide a non-zero value for 'b'."
            )
        result = a / b
    
    return CalculatorResponse(
        result=result,
        operation=operation,
        a=a,
        b=b
    )

# =============================================================================
# 3. USER REGISTRATION API
# =============================================================================

class UserRegistrationRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v
    
    @validator('username')
    def validate_username(cls, v):
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters long')
        return v

class UserRegistrationResponse(BaseModel):
    message: str
    user_id: int
    username: str
    email: str

class User(BaseModel):
    user_id: int
    username: str
    email: str

@app.post("/register", response_model=UserRegistrationResponse)
async def register_user(request: UserRegistrationRequest):
    """
    Register a new user with username, email, and password.
    Validates email format and password length.
    """
    # Check if user already exists
    for user in registered_users:
        if user.email == request.email:
            raise HTTPException(
                status_code=400,
                detail="User with this email already exists"
            )
        if user.username == request.username:
            raise HTTPException(
                status_code=400,
                detail="Username already taken"
            )
    
    # Create new user
    user_id = len(registered_users) + 1
    new_user = User(
        user_id=user_id,
        username=request.username,
        email=request.email
    )
    
    registered_users.append(new_user)
    
    return UserRegistrationResponse(
        message="User registered successfully",
        user_id=user_id,
        username=request.username,
        email=request.email
    )

@app.get("/users", response_model=List[User])
async def get_registered_users():
    """
    Get list of all registered users (bonus requirement).
    """
    return registered_users

# =============================================================================
# ROOT ENDPOINT
# =============================================================================

@app.get("/")
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "message": "Welcome to Multi-Purpose API",
        "endpoints": {
            "POST /multiply": "Multiply two integers",
            "POST /calculator": "Perform arithmetic operations",
            "POST /register": "Register a new user",
            "GET /users": "Get list of registered users",
            "GET /docs": "API documentation"
        }
    }

# =============================================================================
# HEALTH CHECK
# =============================================================================

@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy", "message": "API is running"}

if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
