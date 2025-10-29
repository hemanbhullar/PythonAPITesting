import jsonpath
import requests
import json

url = "https://reqres.in/api/users/2"

my_headers = {
    "x-api-key": "reqres-free-v1"
}

#Read Input Json file
file = open("../CreateUser.json", 'r')
json_input = file.read()

request_json = json.loads(json_input)

print(request_json)

response = requests.put(url, request_json, headers=my_headers)

#Validating response code
assert response.status_code==200

print(response.content)

#Fetch Header from response
print("Header")
print(response.headers)


#Parse response to json format
response_json = json.loads(response.text)

updated_li = jsonpath.jsonpath(response_json, 'updatedAt')
print(updated_li[0])
