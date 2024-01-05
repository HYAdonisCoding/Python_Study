# -*- coding: utf-8 -*-
import re
import json
import ssl
import urllib.request, urllib.parse, urllib.error

import certifi
import requests


def main():
    print('Hello, World!')

def getData() :
    # url = 'https://we.51job.com/api/job/search-pc?api_key=51job&timestamp=1703576335&keyword=Python&searchType=2&function=&industry=&jobArea=010000&jobArea2=&landmark=&metro=&salary=&workYear=&degree=&companyType=&companySize=&jobType=&issueDate=&sortType=0&pageNum=2&requestId=51da10f28a7ef27acf6f2ba865254f9f&pageSize=20&source=1&accountId=44930433&pageCode=sou%7Csou%7Csoulb'
    # url = "https://search.51job.com/list/090200,000000,0000,0,9,99,python,2,3.html?lang=c&postchannel=0000Gworkyear=99&"
    #url ="https://www3.nhk.or.jp/news/json16/word/0000967_002.json'
    # #askURL(url)
    # result = open('result.html','r', encoding='utf-8')
    # data = re.findall(r"\"engine_search_result\":(.+?),\"jobid_count\"", str(result.readlines()))
    # print(data[0])
    # jsonObj = json.Loads(data[0])
    # for item in jsonObj:
    #     print(item['job_name'] + ':'+ item['company_name'])
    url = "https://we.51job.com/api/job/search-pc?api_key=51job&timestamp=1703578583&keyword=python&searchType=2&function=&industry=&jobArea=010000&jobArea2=&landmark=&metro=&salary=&workYear=&degree=&companyType=&companySize=&jobType=&issueDate=&sortType=0&pageNum=3&requestId=eb633f0044b5a0da780a52e5308a8ec5&pageSize=20&source=1&accountId=44930433&pageCode=sou%7Csou%7Csoulb"
    url = "https://www.zhipin.com/wapi/zpgeek/search/joblist.json?scene=1&query=python&city=101010100&experience=&payType=&partTime=&degree=&industry=&scale=&stage=&position=&jobType=&salary=&multiBusinessDistrict=&multiSubway=&page=2&pageSize=30"
    getJson(url)

def getJson(url):
    headers = {
        # "User-Token": "e986beb236d7c133bdfaf1cbbacf1035658a827e",     
        # "Uuid": "65b9e377939dcf739aa00f19a38bcd96",     
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        # "Accept": "application/json, text/plain, */*",
        # "Accept-Encoding": "gzip, deflate, br",
        # "Accept-Language": "zh-CN,zh;q=0.9",
        # "Account-Id": "44930433",
        # "Connection": "keep-alive",
        "Cookie": "***REDACTED***",
    }

    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        req = urllib.request.Request(url, headers=headers)
        
        response = urllib.request.urlopen(req, context=ssl_context)
        
        json = response.read().decode('utf-8', errors='replace')
        print(json)
        # 处理响应的代码
    except Exception as e:
        print(f"Error: {e}")
def askURL() :
    pass

def getGithub():
    url = "https://github.com/HYAdonisCoding"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
        # "Cookie": "***REDACTED***"
    }
    temp = '***REDACTED***'
    # 稳妥方案
    cookie_list = temp.split("; ")
    cookies = {cookie.split('=')[0]: cookie.split('=')[0]for cookie in cookie_list}
    # cookies = {}
    # for cookie in cookie list:cookies [cookie.split('=') [0Y= cookie.split('=')[-1]
    print(cookies)
    response = requests.get(url,headers=headers)
    with open("51Job/Spider/github_without_cookies.html","wb")as f:
        f.write(response. content)

def get51JobData(args=""):
    url = "https://we.51job.com/pc/search?jobArea=090200&keyword=python&searchType=2&sortType=0&metro="
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        # "Cookie": "***REDACTED***",
    }
    temp = '***REDACTED***'
    # 稳妥方案
    cookie_list = temp.split("; ")
    cookies = {cookie.split('=')[0]: cookie.split('=')[0]for cookie in cookie_list}
    # cookies = {}
    # for cookie in cookie list:cookies [cookie.split('=') [0Y= cookie.split('=')[-1]
    print(cookies)
    response = requests.get(url,headers=headers, cookies=cookies)
    with open("51Job/Spider/51_with_cookies.html","wb")as f:
        f.write(response. content)

def getCookies():
    url = 'http://www.baidu.com'
    response = requests.get(url)
    print(response.cookies)
    dict_cookies = requests.utils.dict_from_cookiejar(response.cookies)
    print('dict_cookies',dict_cookies)
    jar_cookies = requests.utils.cookiejar_from_dict(dict_cookies)
    print('jar_cookies',jar_cookies)
    
if __name__ == '__main__':
    # getData()
    # getGithub()
    getCookies()
    main()