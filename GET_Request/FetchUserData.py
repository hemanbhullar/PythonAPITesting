import requests
import json
import jsonpath
#API URI

url = "https://reqres.in/api/users?page=2"

#Send Get Request
response = requests.get(url)

#parse response to json format
json_response = json.loads(response.text)
# print(json_response)

#Fetch value using jsonpath
pages = jsonpath.jsonpath(json_response, 'total_pages')

print(pages[0])
assert pages[0] == 2

for i in range(0, 3):
    first_name = jsonpath.jsonpath(json_response, 'data['+str(i)+'].first_name')
    print(first_name[0])


#Validate Status Code
# print(response.status_code)
#
# assert response.status_code==200
#
# print("header")
# print(response.headers)
# print(response.headers.get("Date"))
# print(response.headers.get("Server"))
#
# print("**************")
#
# print("Fetch Cookies")
# print(response.cookies)
#
# print("Encoding")
# print(response.encoding)
#
# print("elapse time")
# print(response.elapsed)
# #Display response content
#
# print(response.content)
# print(response.headers)