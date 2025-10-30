import requests
import json
import jsonpath
from requests.auth import HTTPBasicAuth
import os

def test_with_authentication():
    username = os.getenv('GITHUB_USERNAME')
    token = os.getenv('GITHUB_TOKEN')

    if not username or not token:
        raise Exception("Please set GITHUB_USERNAME and GITHUB_TOKEN environment variables")

    response = requests.get('https://api.github.com/user',
                          auth=HTTPBasicAuth(username, token))
    print(response.text)