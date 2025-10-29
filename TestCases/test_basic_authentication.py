import requests
import json
import jsonpath
from requests.auth import HTTPBasicAuth

def test_with_authentication():
    response = requests.get('https://api.github.com/user', auth=HTTPBasicAuth('hemanbhullar', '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'))
    print(response.text)