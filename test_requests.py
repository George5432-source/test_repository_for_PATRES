import requests


def test_get_request():
    response = requests.get('https://jsonplaceholder.typicode.com/posts/1')

    assert response.status_code == 200, f'Ожидался статус код ОК, но получен {response.status_code}'

    assert response.headers['Content-Type'].startswith('application/json')

    jsonified = response.json()
    expected_fields = {"id", "userId", "title", "body"}
    assert expected_fields.issubset(jsonified.keys()), (
        f'Отсутствуют поля: {expected_fields - jsonified.keys()}'
    )


def test_post_request():
    url = 'https://jsonplaceholder.typicode.com/posts'
    payload = {
        "title": "My New Post",
        "body": "This is the content of the post",
        "userId": 1
    }

    response = requests.post(url, json=payload)


    assert response.status_code == 201, f'Ожидался статус 201, но получен {response.status_code}'


    jsonified = response.json()
    assert "id" in jsonified, "Созданный пост не содержит поле 'id'"

    print("POST test passed!", jsonified)



def test_delete_request():
    url = 'https://jsonplaceholder.typicode.com/posts/1'

    response = requests.delete(url)


    assert response.status_code == 200, f'Ожидался статус 200 или 204, но получен {response.status_code}'


    if response.text:
        try:
            jsonified = response.json()
            print("Response JSON:", jsonified)
        except ValueError:
            raise AssertionError("Ответ должен быть пустым или валидным JSON")

    print("DELETE test passed!")


def test_invalid_request():
    url = 'https://jsonplaceholder.typicode.com/posts/1112121212'

    response = requests.get(url)

    assert response.status_code == 404, f'Ожидался 404, но получен {response.status_code}'