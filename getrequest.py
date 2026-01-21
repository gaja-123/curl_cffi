from curl_cffi import requests

resp=requests.get("https://httpbin.org/get")
print(resp.status_code)
print(resp.json())

for i in resp.json():
    print(i)