from curl_cffi import requests

proxies={
    "http":"101.255.211.41:1111"
}
resp=requests.get("https://httpbin.org/get",impersonate='chrome120',proxies=proxies)

print(resp.json())


data={
    "Name":"Mr.Bean",
    "Genre":"Comedy"
}

resp=requests.post("https://httpbin.org/post",data=data,proxies=proxies,impersonate='chrome120')

print(resp.json())