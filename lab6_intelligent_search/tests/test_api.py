from fastapi.testclient import TestClient

from lab6_intelligent_search.api.main import app


client = TestClient(app)


def test_home():
    response = client.get('/')

    assert response.status_code == 200
    assert response.json()['post_endpoint'] == '/find-route'


def test_find_route_post():
    response = client.post(
        '/find-route',
        json={'start': 'A', 'goal': 'F'}
    )

    assert response.status_code == 200
    assert response.json() == {'path': ['A', 'C', 'F'], 'cost': 7}


def test_find_route_get():
    response = client.get('/find-route?start=A&goal=F')

    assert response.status_code == 200
    assert response.json() == {'path': ['A', 'C', 'F'], 'cost': 7}
