import requests
def grab_orders(washId,token, bucketNumber, channel=3,  way="QUICK_WASH"):
    url = "https://hxxs.mrrac.com/order/saveDorOrder"
    headers = {
        'Host': 'hxxs.mrrac.com',
        'Connection': 'keep-alive',
        'xweb_xhr': '1',
        'from-agent': 'wxmini',
        'api-version': '1.0.0',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x63090a1b)XWEB/11275',
        'token': token,
        'Content-Type': 'application/json;charset=UTF-8',
        'Accept': '*/*',
        'Sec-Fetch-Site': 'cross-site',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Dest': 'empty',
        'Referer': 'https://servicewechat.com/wxf3d088fc4d192e93/113/page-frame.html',
        'Accept-Language': 'zh-CN,zh;q=0.9'
    }

    data = {
        "bucketNumber": bucketNumber,  # 使用双引号
        "channel": channel,
        "washId": washId,
        "washTypeCode":  way  # 使用双引号
    }

    response = requests.post(url=url, headers=headers, json=data)
    return response.json()

if __name__ == '__main__':
    token = 'ssqYBnQ2%2F1hSVp5TvOwXbsrZTQ4WMa6TPh6pnSQ7zFgclImcZwTMVY1rNmrLn0jyfqCs%2FkOeoAcDnRJBlQbjplxtxzk%2FV9RrgSBokIDHX%2F%2BTWj2%2FduRfgFZoUSimS%2FHSY6nZbkkX3ZCgtI%2BMeEENKvV%2FFDjNYCkOmHONXJPuke1W%2BaGaen8vQzmI4X7yuCe1Z359Ddiv1MfI7n3nvVvv%2B%2B4llUPoQRo2ShIqAEFtEafsAXioEMxhRx4OfVyXfTMdYRlBsI8sj4bpCpkQ7T0iIEuywrX%2BfdfwH7Xpqg0qV%2F7d4TzXlBf49eqeakm76lZomKcDp%2Bbz3mTCDnDTUqdvOQ%3D%3D'
    bucketNumber = '0003328992'
    # 解码 JWT (无密钥解码)
    # print(grab_orders(washId=8050,token=token,bucketNumber=bucketNumber,channel=2))
    # print(grab_orders(washId=8018,token=token,bucketNumber=bucketNumber,channel=3))