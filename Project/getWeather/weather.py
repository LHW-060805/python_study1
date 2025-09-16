import requests
from lxml import etree
import csv

def getWeather(url):
    weather_info=[]
    headers={
        'User-Agent':'Mozilla/5.0(Window NI 6.1; WOW64)AppleWebKit/535.1(KHTML,like Gecko)Chrome/16.0.912.60 Safari/535.1'
    }
    resp=requests.get(url,headers=headers)
    resp_html=etree.HTML(resp.text)
    resp_list=resp_html.xpath('//*[@id="main"]/table/tr')