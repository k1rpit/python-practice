import requests
import pprint

""" запрос """

'''
url = "https://www.google.com"

response = requests.get(url)
print(response.status_code) # code web 1xx 2xx 3xx 4xx 5xx
print(response.ok) # if res == 2xx 1xx

#print(response.text) # res in unicode
#print(response.content) # res in bytes
'''


""" json """ 

'''
url = "https://api.github.com"
response = requests.get(url)
print(response.status_code)
response_json = response.json()
pprint.pprint(response_json)
'''

""" head """

'''
user_agent = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'}
url = "https://api.github.com"

response = requests.get(url, headers=user_agent)

print(response.headers)
print(response.request.headers)
'''

""" GET parms """

'''
params = {'q': "python"}
url = "https://api.github.com"

response = requests.get(url, params=params)

response_json = response.json()

pprint.pprint(response_json)
'''

""" COOCIE """

'''
cookies = {'session_token': "123456789"}
url = "https://httpbin.org/cookies"
response = requests.get(url, cookies=cookies)
print(response.text)
'''

""" SESSION """
'''
with requests.Session() as ses:
    ses.get('https://httpbin.org/cookies/set/sessioncookie/123456789')
    res = ses.get('https://httpbin.org/cookies')

    print(res.text)
'''

""" POST """

'''
data = {"key": "value"}

url = "https://httpbin.org/post"
response = requests.post(url,data=data)
print(response.text)
'''

""" GET FILE """

'''
url = "https://sun9-55.vkuserphoto.ru/s/v1/ig2/HG41SScvHjOka5VhFKQshIKIx-uqhRp1hDkplGbOt-LkuMupDV-HEsK9cqLjBgBXBzysd5v3Nlxvb2O2J8_v7SXMfguptw.jpg?quality=95&as=32x45,48x67,72x101,108x151,160x224,240x335,360x503,480x671,540x755,640x894,720x1006,916x1280&from=bu&u=OsgU9tPsHe2Pe4fE1KHQKc9BvP2I1vtC-KWDv8MwWOc&cs=916x0"

res = requests.get(url,timeout = 1)

with open('image.png' , 'wb') as f:
    f.write(res.content)
'''



ip = '8.8.8.8'
url = f'http://ip-api.com/json/{ip}'

def check_code_ok(url: str):
    def decorator(func):
        def inner(*argv,**kwargs):
            res_url_check = requests.get(url)
            if res_url_check.ok:
                res = func(*argv,**kwargs)
            else:
                res = None
            return res
        return inner
    return decorator

        
@check_code_ok(url=url)
def get_data_sity_ip(url: str, timeout: str) -> str:
    res = requests.get(url,timeout=timeout)
    res = res.json()
    return res["city"]

print(get_data_sity_ip(url=url,timeout=1))