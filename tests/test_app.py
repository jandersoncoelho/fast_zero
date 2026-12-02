from http import HTTPStatus


def test_root_deve_retornar_ok_e_ola_mundo(client):

    response = client.get('/')  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {'message': 'Olá Mundo!'}  # Assert


def test_exercicio_ola_mundo_em_html(client):
    response = client.get('/html')

    assert response.status_code == HTTPStatus.OK
    assert '<h1> Olá Mundo </h1>' in response.text


def test_create_user(client):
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


def test_read_users(client):
    # Primeiro, criamos alguns usuários para testar a leitura
    user_data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'password': 'secret',
    }
    client.post('/users/', json=user_data)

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