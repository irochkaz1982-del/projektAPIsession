from fastapi.testclient import TestClient
from main import app
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base



client = TestClient(app)
# client.cookies.set("auto", "TT")




def test_client():
    response = client.get("/health_check")
    assert response.status_code == 200

test_users = {
    "name": "Tom",
    "age": 1980,
    "password": "1234"
}
def test_reg():
    response = client.post("/users/users", json=test_users)
    assert response.status_code == 200
    print(response.json())

def test_autor():
    response = client.post("/users/auto", json=test_users)
    assert response.status_code == 200
    print(response.json())

test_users_change = {
    "name": "Tom",
    "age": 1996,
    "password": "1222"
}

def test_change_age():
    response = client.patch("/users/change_age", json=test_users_change)
    print(client.cookies)
    assert response.status_code == 200

    
def test_change_pass():
    response = client.patch("/users/change_password", json=test_users_change)
    assert response.status_code == 200
    





