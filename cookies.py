from curl_cffi import requests

session=requests.Session()
session.set("https://httpbin.org/cookies/set?user=xyz")
resp=session.get("https://httpbin.org/cookies")

print(resp.json())