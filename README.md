# Multi-Purpose FastAPI Application

A comprehensive FastAPI application that implements three different API requirements:

1. **Multiplication API** - Multiply two integers with validation
2. **Simple Calculator API** - Perform basic arithmetic operations
3. **User Registration API** - Register users with email and password validation

## Features

### 1. Multiplication API (`/multiply`)
- **Method**: POST
- **Purpose**: Multiply two integers
- **Validation**: Ensures both inputs are integers
- **Response**: Returns the result with operation details

### 2. Simple Calculator API (`/calculator`)
- **Method**: POST
- **Purpose**: Perform arithmetic operations (add, subtract, multiply, divide)
- **Operations**: Addition, subtraction, multiplication, division
- **Error Handling**: Graceful handling of division by zero
- **Validation**: Validates operation type

### 3. User Registration API (`/register`)
- **Method**: POST
- **Purpose**: Register new users
- **Validation**: 
  - Email format validation
  - Password minimum length (8 characters)
  - Username minimum length (3 characters)
  - Duplicate email/username prevention
- **Bonus**: In-memory user storage with GET endpoint to retrieve all users

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI server:
```bash
uvicorn main:app --reload
```

2. The API will be available at: `http://localhost:8000`

3. Access the interactive API documentation at: `http://localhost:8000/docs`

## API Endpoints

### Root Endpoints
- `GET /` - API information and available endpoints
- `GET /health` - Health check endpoint

### Multiplication API
- `POST /multiply` - Multiply two integers

**Request Body:**
```json
{
  "a": 5,
  "b": 3
}
```

**Response:**
```json
{
  "result": 15,
  "operation": "multiplication",
  "a": 5,
  "b": 3
}
```

### Calculator API
- `POST /calculator` - Perform arithmetic operations

**Request Body:**
```json
{
  "a": 10,
  "b": 5,
  "operation": "add"
}
```

**Available Operations:**
- `add` - Addition
- `subtract` - Subtraction
- `multiply` - Multiplication
- `divide` - Division

**Response:**
```json
{
  "result": 15.0,
  "operation": "add",
  "a": 10.0,
  "b": 5.0
}
```

### User Registration API
- `POST /register` - Register a new user
- `GET /users` - Get all registered users (bonus feature)

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john.doe@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user_id": 1,
  "username": "john_doe",
  "email": "john.doe@example.com"
}
```

## Testing

### Using the Test Script
Run the comprehensive test script:
```bash
python test_api.py
```

### Using curl

**Multiplication API:**
```bash
curl -X POST "http://localhost:8000/multiply" \
     -H "Content-Type: application/json" \
     -d '{"a": 5, "b": 3}'
```

**Calculator API:**
```bash
curl -X POST "http://localhost:8000/calculator" \
     -H "Content-Type: application/json" \
     -d '{"a": 10, "b": 5, "operation": "add"}'
```

**User Registration API:**
```bash
curl -X POST "http://localhost:8000/register" \
     -H "Content-Type: application/json" \
     -d '{"username": "john_doe", "email": "john.doe@example.com", "password": "securepassword123"}'
```

### Using Postman
1. Import the API endpoints into Postman
2. Set the base URL to `http://localhost:8000`
3. Use the provided request bodies for testing

## Error Handling

The API includes comprehensive error handling:

- **Validation Errors**: Pydantic validation for input data
- **Division by Zero**: Custom error message for calculator division
- **Duplicate Users**: Prevention of duplicate email/username registration
- **Invalid Operations**: Validation of calculator operation types

## Dependencies

- `fastapi==0.104.1` - Web framework
- `uvicorn[standard]==0.24.0` - ASGI server
- `pydantic[email]==2.5.0` - Data validation
- `email-validator==2.1.0` - Email validation

## Project Structure

```
.
├── main.py              # Main FastAPI application
├── test_api.py          # Comprehensive test script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```
