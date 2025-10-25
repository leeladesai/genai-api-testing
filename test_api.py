import requests
import json
import time

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_multiplication_api():
    """Test the multiplication API endpoint"""
    print("=" * 50)
    print("TESTING MULTIPLICATION API")
    print("=" * 50)
    
    # Test valid multiplication
    print("\n1. Testing valid multiplication (5 * 3):")
    response = requests.post(f"{BASE_URL}/multiply", json={"a": 5, "b": 3})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test with negative numbers
    print("\n2. Testing multiplication with negative numbers (-4 * 7):")
    response = requests.post(f"{BASE_URL}/multiply", json={"a": -4, "b": 7})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test with zero
    print("\n3. Testing multiplication with zero (0 * 10):")
    response = requests.post(f"{BASE_URL}/multiply", json={"a": 0, "b": 10})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

def test_calculator_api():
    """Test the calculator API endpoint"""
    print("\n" + "=" * 50)
    print("TESTING CALCULATOR API")
    print("=" * 50)
    
    operations = [
        {"operation": "add", "a": 10, "b": 5, "expected": 15},
        {"operation": "subtract", "a": 10, "b": 5, "expected": 5},
        {"operation": "multiply", "a": 10, "b": 5, "expected": 50},
        {"operation": "divide", "a": 10, "b": 5, "expected": 2},
    ]
    
    for i, op in enumerate(operations, 1):
        print(f"\n{i}. Testing {op['operation']} operation ({op['a']} {op['operation']} {op['b']}):")
        response = requests.post(f"{BASE_URL}/calculator", json=op)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        if response.status_code == 200:
            result = response.json()["result"]
            print(f"Expected: {op['expected']}, Got: {result}, Match: {result == op['expected']}")
    
    # Test division by zero
    print(f"\n5. Testing division by zero (10 / 0):")
    response = requests.post(f"{BASE_URL}/calculator", json={"operation": "divide", "a": 10, "b": 0})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

def test_user_registration_api():
    """Test the user registration API endpoint"""
    print("\n" + "=" * 50)
    print("TESTING USER REGISTRATION API")
    print("=" * 50)
    
    # Test valid registration
    print("\n1. Testing valid user registration:")
    user_data = {
        "username": "john_doe",
        "email": "john.doe@example.com",
        "password": "securepassword123"
    }
    response = requests.post(f"{BASE_URL}/register", json=user_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test registration with invalid email
    print("\n2. Testing registration with invalid email:")
    invalid_email_data = {
        "username": "jane_doe",
        "email": "invalid-email",
        "password": "securepassword123"
    }
    response = requests.post(f"{BASE_URL}/register", json=invalid_email_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test registration with short password
    print("\n3. Testing registration with short password:")
    short_password_data = {
        "username": "jane_doe",
        "email": "jane.doe@example.com",
        "password": "short"
    }
    response = requests.post(f"{BASE_URL}/register", json=short_password_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test duplicate email registration
    print("\n4. Testing duplicate email registration:")
    duplicate_email_data = {
        "username": "john_doe2",
        "email": "john.doe@example.com",  # Same email as first user
        "password": "anotherpassword123"
    }
    response = requests.post(f"{BASE_URL}/register", json=duplicate_email_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test duplicate username registration
    print("\n5. Testing duplicate username registration:")
    duplicate_username_data = {
        "username": "john_doe",  # Same username as first user
        "email": "john.doe2@example.com",
        "password": "anotherpassword123"
    }
    response = requests.post(f"{BASE_URL}/register", json=duplicate_username_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test getting registered users
    print("\n6. Testing get registered users:")
    response = requests.get(f"{BASE_URL}/users")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

def test_root_endpoints():
    """Test root and health check endpoints"""
    print("\n" + "=" * 50)
    print("TESTING ROOT ENDPOINTS")
    print("=" * 50)
    
    # Test root endpoint
    print("\n1. Testing root endpoint:")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test health check
    print("\n2. Testing health check endpoint:")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

def main():
    """Run all API tests"""
    print("Starting API Tests...")
    print("Make sure the FastAPI server is running on http://localhost:8000")
    print("You can start it with: uvicorn main:app --reload")
    
    try:
        # Test if server is running
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code != 200:
            print("❌ Server is not running or not responding properly")
            return
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to server. Please make sure it's running on http://localhost:8000")
        return
    
    print("✅ Server is running, starting tests...\n")
    
    # Run all tests
    test_root_endpoints()
    test_multiplication_api()
    test_calculator_api()
    test_user_registration_api()
    
    print("\n" + "=" * 50)
    print("ALL TESTS COMPLETED")
    print("=" * 50)

if __name__ == "__main__":
    main()
