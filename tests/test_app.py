from http import HTTPStatus

from fastapi.testclient import TestClient


def test_root_deve_retornar_ok_e_ola_mundo(client: TestClient):

    response = client.get('/')  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {'message': 'Olá Mundo!'}  # Assert


def test_exercicio_ola_mundo_em_html(client: TestClient):
    response = client.get('/html')

    assert response.status_code == HTTPStatus.OK
    assert '<h1> Olá Mundo </h1>' in response.text


def test_create_user(client: TestClient):
    user_data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'password': 'secret',
    }

    response = client.post('/users/', json=user_data)

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'id': 1,
        'name': 'John Doe',
        'email': 'john.doe@example.com',
    }


def test_read_users(client: TestClient):

    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [
            {
                'id': 1,
                'name': 'John Doe',
                'email': 'john.doe@example.com',
            }
        ]
    }


def test_update_user(client: TestClient):

    response = client.put(
        '/users/1',
        json={
            'name': 'Jane Doe',
            'email': 'jane.doe@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'name': 'Jane Doe',
        'email': 'jane.doe@example.com',
    }


def test_delete_user(client: TestClient):
    response = client.put(
        '/users/1',
        json={
            'name': 'Jane Doe',
            'email': 'jane.doe@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'name': 'Jane Doe',
        'email': 'jane.doe@example.com',
    }
