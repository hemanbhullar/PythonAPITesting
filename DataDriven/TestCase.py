import requests
import json
import jsonpath
import openpyxl

from DataDriven import Library


def test_add_multiple_students():
    #API
    api_url = "https://thetestingworldapi.com/api/studentsDetails"
    file = open("../APIAutomation/RequestJson.json")
    json_request = json.loads(file.read())
    #Excel Code

    obj = Library.Common("../APIAutomation/Test Data.xlsx", "Sheet1")
    col = obj.fetch_column_count()
    row = obj.fetch_row_count()
    keyList = obj.fetch_key_name()

    for i in range(2, row+1):
        updated_json_request = obj.update_request_with_data(i, json_request, keyList)
        response = requests.post(api_url, updated_json_request)
        print(response)
