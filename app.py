from flask import Flask, render_template, request, jsonify
import sys
import time
from hxxs_get_swin import get_washers
from hxxs_order import grab_orders

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/snatch', methods=['POST'])
def snatch():
    # 从前端接收参数
    token = request.form.get('token')
    bucketNumber = request.form.get('bucketNumber')
    way = request.form.get('way')
    exclude_list = request.form.get('excludeList', '')
    excluded_numbers = [int(x.strip()) for x in exclude_list.split(',') if x.strip().isdigit()]

    # 简单校验
    if not all([token, bucketNumber, way]):
        return jsonify(success=False, msg='请填写所有字段')

    # 调用抢单逻辑，循环查询
    while True:
        washers_msg = get_washers(token)
        if not washers_msg['success']:
            return jsonify(success=False, msg='查询错误')
        washers = washers_msg['data']
        # 根据第一个机房 ID 决定 channel
        channel = 2 if washers[0]['washRoomId'] == 1799 else 3
        for washer in washers:
            if washer['stateName'] == '可用' and washer['washroomNumber'] not in excluded_numbers:
                start_time = time.time()
                order_msg = grab_orders(washer['washId'], token, bucketNumber, channel=channel, way=way)
                end_time = time.time()
                if order_msg['success']:
                    return jsonify(
                        success=True,
                        msg=f"{washer['washAllInfo']} 抢单成功，用时 {end_time - start_time:.2f} 秒。 ⭐请前往小程序进行付款⭐",
                        order=order_msg['data']
                    )
        time.sleep(1)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8089, debug=False)