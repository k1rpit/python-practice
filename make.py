import requests
from pprint import pprint

class GetWeb:
    def __init__(self,*,url: str, timeout: int) -> None:
        self.url = url
        self.timeout = timeout

    def get_data(self) -> dict:
        res_data = requests.get(self.url,timeout=self.timeout)
        res_data_js = res_data.json()
        return res_data_js
        

get_web = GetWeb(url='https://aether.epias.ltd/ip2country/192.122.93.10/?full=true',timeout=2)

res = get_web.get_data()
pprint(res)