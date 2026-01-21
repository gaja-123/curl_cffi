from curl_cffi import requests

resp=requests.get("https://httpbin.org/headers",impersonate="chrome120")

print(resp.json())
