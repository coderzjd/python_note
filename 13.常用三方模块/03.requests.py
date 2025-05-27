import requests
def get_info():
    res = requests.get("https://www.baidu.com")
    if res.status_code == 200:
        return res.text
    else:
        return "Error: Unable to fetch data"
info = get_info()
print(info)
    
    