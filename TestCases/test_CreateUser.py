import jsonpath
import requests
import json

url = "https://reqres.in/api/users"

my_headers = {
    "x-api-key": "reqres-free-v1"
}

def test_create_new_user():
    #Read Input Json file
    file = open("../APIAutomation/CreateUser.json", 'r')
    json_input = file.read()
    request_json = json.loads(json_input)
    print(request_json)
    response = requests.post(url, request_json, headers=my_headers)
    #Validating response code
    assert response.status_code==201
    print(response.content)
    #Fetch Header from response
    print("Header")
    print(response.headers)
    print(response.headers.get("Content-Length")+"content Length")
    #Parse response to json format
    response_json = json.loads(response.text)
    #Pick Id using json path
    id = jsonpath.jsonpath(response_json, "id")
    print(id[0])

def test_create_other_user():
    #Read Input Json file
    file = open("../APIAutomation/CreateUser.json", 'r')
    json_input = file.read()
    request_json = json.loads(json_input)
    print(request_json)
    response = requests.post(url, request_json, headers=my_headers)
    #Parse response to json format
    response_json = json.loads(response.text)
    #Pick Id using json path
    id = jsonpath.jsonpath(response_json, "id")
    print(id[0])
