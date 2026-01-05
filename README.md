## 华南农业大学小五山浣熊校园抢洗衣机脚本

本人由于经常抢不到洗衣机，所以开发了这个脚本。现在小五山换了供应商，这个脚本在小五山快失效了。但是方法和接口是不变的，我开源这个代码仅供学习交流使用，侵删。小五山虽然不能用了，但是其他学校如果有用浣熊校园，可以参考本项目的开发。

## 使用方式

1. 代码说明

```yaml
Hxxy
 |- templates
  	|- index.html # 前端页面
  |- app.py # 主项目运行文件
  |- hxxs_get_swin.py # 切换洗衣房和获取洗衣机的接口文件
  |- hxxs_order.py # 抢单接口
```

2. 这是一个非常简单的代码，直接python运行就好

```shell
# 克隆项目
git Clone https://github.com/Lide4Code/Hxxy.git
# 进入目录
cd Hxxy
# 执行主py文件
python app.py
```

3. 运行结果截图

![image-20260105150310829](assets/image-20260105150310829.png)

4. 浣熊校园**必须获取**的两个参数

`token`和`桶编号`，其中`token`是要抓包获取,`桶编号`可以查看自己的洗衣桶的编号



## 抓包获取Token

1. 抓包类似浏览器的F12, 查看接口信息。但是有些应用不在浏览器里，比如微信。这就要我们用Fiddler这些类似浏览器的F12的软件来进行抓包。但是有些**微信小程序不支持Fiddler进行抓包**。但是上有政策，下就有对策。我们可以使用`Charles` + `Burp Suite`来抓取微信小程序的包（**PC端**）。

![image-20260105163734231](assets/image-20260105163734231.png)

```
原理（可以不看）
成功的原因是搭建了一条最优链路：
微信小程序 -> Charles： 利用 Charles 强大的协议兼容性（SOCKS/HTTP2）和稳定性，成功建立了连接并解密了流量。
Charles -> Burp： 利用 Charles 的外部代理功能，把处理好的干净数据喂给 Burp。
Burp： 让你舒适地进行分析。
Fiddler 抓不到，大概率是因为它倒在了非标准协议（SOCKS）或者HTTPS 解密失败（证书信任）这两个环节上。

协议支持的差异 (最关键的原因)
Charles配置了 SOCKS Proxy（端口 8889）
Fiddler Classic： 主要设计用于捕获 HTTP/HTTPS 流量。对于非 HTTP 协议的流量（比如 TCP 通道、WebSocket 的某些变种），或者 App 强制走 SOCKS 代理的流量，Fiddler 的捕获能力较弱，配置起来也非常麻烦。
Charles： 对 SOCKS 协议 的支持非常完善（就是你刚才配置的那一步）。微信小程序、某些使用了特殊网络库的 App，有时不会走标准的 HTTP 代理，而是走 SOCKS 通道。Charles 开了 SOCKS 监听，就能像网兜一样把这些漏网之鱼接住。
```

2. 首先前往链接下载Charles和Burp Suite, 我是下载的最新版本。

```shell
# Charles
https://www.charlesproxy.com/download
# Burp Suite
https://portswigger.net/burp/communitydownload
```

3. 打开Charles，先安装Charles的根证书到**受信任的根证书颁发机构**

![image-20260105150554190](assets/image-20260105150554190.png)

<img src="assets/image-20260105150956493.png" alt="image-20260105150956493" width="400" />

<img src="assets/image-20260105151303950.png" alt="image-20260105150956493" width="400" />

4.证书安装完成，接下来继续配置代理信息，点击proxy选项。选择下面图示内容：

![image-20260105151943301](assets/image-20260105151943301.png)

<img src="assets/image-20260105152133803.png" alt="image-20260105150956493" width="600" />

```
原理（可以不看）
在网络世界里，你的电脑（客户端）和服务器之间原本是直接对话的。
不配置代理时： 电脑 <---> 服务器
配置代理后： 电脑 <---> Charles (中间人) <---> 服务器
“配置代理信息”就是设置 Charles 这个“中间人”的监听规则。你必须在 Charles 里开一个端口（比如 8888），然后把电脑的网络请求都指向这个端口，Charles 才能截获并记录下这些数据供你分析。

HTTP 设置是为了抓普通的网页和接口数据。
SOCKS 设置是为了对付那些比较“顽固”或特殊的 App 流量。
```

5. 接下来点击SSL Proxying Settings，开启SSL代理。`*:*`是代表解密任意端口和域名。

![image-20260105152717195](assets/image-20260105152717195.png)

![image-20260105154427883](assets/image-20260105154427883.png)



```
原理（可以不看）
1. 为什么要开启 SSL Proxying？
如果不配置（默认情况）： 现在的 App 和网页几乎全都是用 HTTPS 加密的。如果不开启这个功能，Charles 虽然能抓到包，但你只能看到一堆乱码或者 unknown，完全看不到里面的文字、图片或接口数据。
配置之后： Charles 会充当“中间人”，伪造证书来解密这些数据，让你能看到明文的请求（Request）和响应（Response）。
2. 为什么要填两个星号 * ？
这里的 * 是通配符（Wildcard），代表“所有”的意思。就是所有域名所有端口的请求我都要解密。
```

6.开启**外部代理**，**其中Web Proxy Server 和 Web Proxy Server都要填127.0.0.1:8091**，为接下来配置将数据包代理到BurpSuite的做准备

![image-20260105160725311](assets/image-20260105160725311.png)

![image-20260105160940995](assets/image-20260105160940995.png)

![image-20260105161047558](assets/image-20260105161047558.png)

```
原理（可以不看）

强强联合：Charles 负责“抓”，Burp Suite 负责“测”

这是安全测试和开发中非常经典的一套组合拳。
Charles 的强项（入口）：
兼容性好： Charles 对移动端（Android/iOS）的抓包非常友好，配置简单，处理 HTTPS 证书问题比 Burp Suite 更顺滑。
连接稳定： 很多时候手机直接连 Burp Suite 会出现连接断开或证书错误，中间加一个 Charles 做“接待员”会稳定很多。

Burp Suite 的强项（大脑）：
功能强大： Burp 是专业的渗透测试工具。它有强大的 Repeater（重发器）、Intruder（暴力破解/参数爆破）、Scanner（漏洞扫描）等功能。
数据分析： Charles 只能“看”数据，但 Burp 可以对数据进行复杂的修改、重放和攻击测试。
结论： 配置外部代理，就是让 Charles 当“搬运工”，把电脑里的数据无缝转运给 Burp Suite 这个“分析师”去处理。
```

7.打开Burp Suite

![image-20260105162036002](assets/image-20260105162036002.png)

![image-20260105162056743](assets/image-20260105162056743.png)

8.接下来配置将数据包代理到BurpSuite的代理选项。

![image-20260105162257214](assets/image-20260105162257214.png)

![image-20260105162452588](assets/image-20260105162452588.png)

9.Burp suite抓包成功，获取浣熊校园的token

![image-20260105162728500](assets/image-20260105162728500.png)

10. 如果想自己爬虫接口（这跟浏览器的F12差不多）：

![image-20260105162952445](assets/image-20260105162952445.png)

教程来源 https://www.52pojie.cn/forum.php?mod=viewthread&tid=1849166&extra=page%3D1&page=2，我这里对该教程进行原理解释和新版本实践
