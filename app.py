from flask import Flask, render_template, request, jsonify
import sys
import time
from hxxs_get_swin import get_washers, swin_room, data2dormitory, data3dormitory
from hxxs_order import grab_orders

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_washers', methods=['POST'])
def get_washers_route():
    token = request.form.get('token')

    if not token:
        return jsonify(success=False, msg='请提供token')

    washers_msg = get_washers(token)
    return jsonify(washers_msg)

@app.route('/switch_dormitory', methods=['POST'])
def switch_dormitory():
    token = request.form.get('token')
    building = request.form.get('building')  # '2' for 2nd building, '3' for 3rd building

    if not token or not building:
        return jsonify(success=False, msg='请提供token和building参数')

    try:
        if building == '2':
            result = swin_room(token, **data2dormitory)
        elif building == '3':
            result = swin_room(token, **data3dormitory)
        else:
            return jsonify(success=False, msg='building参数错误，应为2或3')

        return jsonify(result)
    except Exception as e:
        return jsonify(success=False, msg=f'切换洗衣房失败: {str(e)}')

@app.route('/snatch', methods=['POST'])
def snatch():
    # 从前端接收参数
    token = request.form.get('token')
    bucketNumber = request.form.get('bucketNumber')
    way = request.form.get('way')
    exclude_list = request.form.get('excludeList', '')
    selected_washers = request.form.get('selectedWashers', '')  # For manual selection
    snatch_all = request.form.get('snatchAll', 'false').lower() == 'true'  # Whether to snatch all
    snatch_mode = request.form.get('snatchMode', 'available')  # 'available' or 'all' (including in-use washers)

    # 简单校验
    if not all([token, bucketNumber, way]):
        return jsonify(success=False, msg='请填写所有字段')

    excluded_numbers = [int(x.strip()) for x in exclude_list.split(',') if x.strip().isdigit()]
    selected_numbers = [int(x.strip()) for x in selected_washers.split(',') if x.strip().isdigit()] if selected_washers else []

    # 调用抢单逻辑，循环查询
    while True:
        washers_msg = get_washers(token)
        if not washers_msg['success']:
            return jsonify(success=False, msg='查询错误')
        washers = washers_msg['data']
        # 根据第一个机房 ID 决定 channel
        channel = 2 if washers[0]['washRoomId'] == 1799 else 3

        for washer in washers:
            # Check if snatch all or specific washer is selected
            should_check = True
            if not snatch_all and selected_numbers:
                should_check = washer['washroomNumber'] in selected_numbers

            # Determine if washer should be considered based on snatch mode
            is_available = washer['stateName'] == '可用'
            is_inuse_with_time = washer['stateName'] in ['洗涤中', '漂洗中', '脱水'] and washer['remainTime'] > 0

            # Check if washer is eligible based on snatch mode
            is_eligible = False
            if snatch_mode == 'available':
                is_eligible = is_available
            elif snatch_mode == 'all':
                is_eligible = is_available or is_inuse_with_time
            else:
                is_eligible = is_available  # default to available only

            if should_check and is_eligible and washer['washroomNumber'] not in excluded_numbers:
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
    app.run(host='0.0.0.0', port=8090, debug=False)