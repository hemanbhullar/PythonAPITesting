import requests

url = "https://reqres.in/api/users/2"

my_headers = {
    "x-api-key": "reqres-free-v1"
}

response = requests.delete(url, headers=my_headers)

assert response.status_code==204