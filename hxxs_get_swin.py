from urllib.parse import unquote

import requests



# 切换洗衣房
def swin_room(token,
              id=1666260,
              dormitoryId=2673,
              dormitoryName='3号楼',
              floorId=15402,
              floorName="1层",
              dormitoryNo=118,
              sex='',
              graduationYear=2027,
              # nickname='hx_q8xxpu6hkvh3'
              nickname='hx_q8xxpu6hkvh3'
              ):

    url = f'https://hxxs.mrrac.com/user/saveUserSelf?obj={{"id":{id},"sex":{sex},"graduationYear":{graduationYear},"communityId":"10136","floorRoomId":"","random":"","nickname":"{nickname}","communityName":"华南农业大学","dormitoryId":{dormitoryId},"dormitoryName":"{dormitoryName}","floorId":{floorId},"floorName":"{floorName}","dormitoryNo":"{dormitoryNo}"}}'

    # print(url)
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
        'Referer': 'https://servicewechat.com/wxf3d088fc4d192e93/115/page-frame.html',
        'Accept-Language': 'zh-CN,zh;q=0.9'
    }
    response = requests.post(url=url, headers=headers)
    return response.json()


data2dormitory = {
    'id': 1666260,
    # "id": 1524912,
    'sex': 1,
    'graduationYear': 2027,
    # 'communityId': '10136',
    # 'floorRoomId': '',
    # 'random': '',
    # 'nickname': 'hx_q8xxpu6hkvh3',
    # 'communityName': '华南农业大学',
    'dormitoryId': '2676',
    'dormitoryName': '2号楼',
    'floorId': '15411',
    'floorName': '1层',
    'dormitoryNo': '111'
}

data3dormitory={
  "id": 1666260,
  # "id": 1524912, # need
  "sex": 1,
  "graduationYear": 2027,
  # "communityId": "10136",
  # "floorRoomId": "",
  # "random": "",
  # "nickname": "hx_q8xxpu6hkvh3",
  # "communityName": "华南农业大学",
  "dormitoryId": 2673,
  "dormitoryName": "3号楼",
  "floorId": 15402,
  "floorName": "1层",
  "dormitoryNo": "118"
}


def get_washers(token):
    url = 'https://hxxs.mrrac.com/home/loadHomeWashList?category=1'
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
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'
    return response.json()


if __name__ == '__main__':
    token = 'ssqYBnQ2%2F1hSVp5TvOwXbsrZTQ4WMa6TPh6pnSQ7zFgclImcZwTMVY1rNmrLn0jyfqCs%2FkOeoAcDnRJBlQbjplxtxzk%2FV9RrgSBokIDHX%2F%2BTWj2%2FduRfgFZoUSimS%2FHSY6nZbkkX3ZCgtI%2BMeEENKvV%2FFDjNYCkOmHONXJPuke1W%2BaGaen8vQzmI4X7yuCe1Z359Ddiv1MfI7n3nvVvv%2B%2B4llUPoQRo2ShIqAEFtEafsAXioEMxhRx4OfVyXfTMdYRlBsI8sj4bpCpkQ7T0iIEuywrX%2BfdfwH7Xpqg0qV%2F7d4TzXlBf49eqeakm76lZomKcDp%2Bbz3mTCDnDTUqdvOQ%3D%3D'
    bucketNumber = '0003328992'
    url = 'https://hxxs.mrrac.com/user/saveUserSelf?obj=%7B%22id%22%3A1666260%2C%22sex%22%3A1%2C%22graduationYear%22%3A2027%2C%22communityId%22%3A%2210136%22%2C%22floorRoomId%22%3A%22%22%2C%22random%22%3A%22%22%2C%22nickname%22%3A%22hx_q8xxpu6hkvh3%22%2C%22communityName%22%3A%22%E5%8D%8E%E5%8D%97%E5%86%9C%E4%B8%9A%E5%A4%A7%E5%AD%A6%22%2C%22dormitoryId%22%3A%222673%22%2C%22dormitoryName%22%3A%223%E5%8F%B7%E6%A5%BC%22%2C%22floorId%22%3A%2215402%22%2C%22floorName%22%3A%221%E5%B1%82%22%2C%22dormitoryNo%22%3A%22118%22%7D'
    # print(swin_room(token,**data3dormitory))
    # print(swin_room(token,**data2dormitory))
