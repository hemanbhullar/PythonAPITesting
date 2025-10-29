import requests
import json
import jsonpath


def test_add_student_data():
    API_URL="https://thetestingworldapi.com/api/studentsDetails"
    file = open("../APIAutomation/RequestJson.json", 'r')
    json_request = json.loads(file.read())
    response = requests.post(API_URL, json_request)
    print(response.text)


def test_get_student_data():
    API_URL="https://thetestingworldapi.com/api/studentsDetails/10697887"
    response = requests.get(API_URL)
    json_response = json.loads(response.text)
    id = jsonpath.jsonpath(json_response, "data.id")
    assert id[0]==10697887

def test_update_student_data():
    API_URL="https://thetestingworldapi.com/api/studentsDetails/10697887"
    file = open("../APIAutomation/RequestJson.json", 'r')
    json_request = json.loads(file.read())
    response = requests.put(API_URL, json_request)
    json_response = json.loads(response.text)
    print(json_response)

def test_delete_student():
    API_URL="https://thetestingworldapi.com/api/studentsDetails/10697887"
    response = requests.delete(API_URL)
    print(response.text)

def test_get_delete_student_data():
    API_URL="https://thetestingworldapi.com/api/studentsDetails/10697887"
    response = requests.get(API_URL)
    json_response = json.loads(response.text)
    id = jsonpath.jsonpath(json_response, "data.id")
    print(id[0])