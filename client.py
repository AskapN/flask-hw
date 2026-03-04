import requests


response = requests.post("http://127.0.0.1:5000/adv",
                          json={
                              "title": "test_2",
                              "body": "test_1",
                              "user": "test_1",
                          },
                          )
print(response.status_code)
print(response.json())

response = requests.get("http://127.0.0.1:5000/adv/1")
print(response.status_code)
print(response.json())

response = requests.patch("http://127.0.0.1:5000/adv/1",
                          json={
                              "user": "test_2",
                              "body": "test_2"
                          },
                          )
print(response.status_code)
print(response.json())

response = requests.patch("http://127.0.0.1:5000/adv/1",
                          json={
                              "user": "test_1",
                              "body": "test_2"
                          },
                          )
print(response.status_code)
print(response.json())

response = requests.delete('http://127.0.0.1:5000/adv/1')
print(response.status_code)
print(response.json())