from fastapi.testclient import TestClient
from main import app
from models.db import db

client = TestClient(app)


def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    #new sheep data
    new_sheep = {
        "id" : 7,
        "name" : "Formula",
        "breed" : "F1",
        "sex": "ram"
    }

    #sends the post request
    response = client.post("/sheep", json=new_sheep)
    #status code response
    assert response.status_code == 201
    #checks response matches sent data
    assert response.json() == new_sheep

    #checks if data has actually been added to the fake database
    # requires that a new index is added with the new_sheep info.
    assert 7 in db.data
    added = db.data[7].model_dump()
    assert added == new_sheep

def test_delete_sheep():
    sheep_id = 2

    # pre-check that id entry is there
    assert sheep_id in db.data
    original = db.data[sheep_id].model_dump()

    # send delete to json
    response = client.delete(f"/sheep/{sheep_id}")

    # expect 200 OK code from the delete response
    assert response.status_code == 200

    # response body should be the deleted sheep (since pop returns what was deleted)
    assert response.json() == original

    # confirm it was removed from the db
    assert sheep_id not in db.data