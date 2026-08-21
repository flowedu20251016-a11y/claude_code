#작업

import requests

respose = requests.get("http://www.naver.com")

print(respose.text)