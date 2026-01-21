from curl_cffi import requests

data={"Name":"Mr.Bean","Type":"Comedy"}

resp=requests.post("https://httpbin.org/post",data=data)

print(resp.json())