from curl_cffi import requests

proxies={

    "http":"101.255.211.41:1111"
}

resp=requests.get("https://httpbin.org/ip",proxies=proxies)

print(resp.json())