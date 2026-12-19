def test_subscribe_successfully(client):
    response = client.post('/subscribe', data={
        'email': 'user@example.com'
    })

    assert response.status_code == 201


def test_subscribe_without_email(client):
    response = client.post('/subscribe', data={})

    assert response.status_code == 400
    assert response.json['error'] == 'Email is required'


def test_subscribe_duplicate_email(client):
    client.post('/subscribe', data={
        'email': 'user@example.com'
    })

    response = client.post('/subscribe', data={
        'email': 'user@example.com'
    })

    assert response.status_code == 409
    assert response.json['error'] == 'Email already registered'


def test_unsubscribe_successfully(client):
    client.post('/subscribe', data={
        'email': 'user@example.com'
    })

    response = client.post('/unsubscribe', data={
        'email': 'user@example.com'
    })

    assert response.status_code == 204


def test_unsubscribe_nonexistent_email(client):
    response = client.post('/unsubscribe', data={
        'email': 'unknown@example.com'
    })

    assert response.status_code == 404
    assert response.json['error'] == 'Email not found'
