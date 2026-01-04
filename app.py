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
    # ... 参数获取部分保持不变 ...
    token = request.form.get('token')
    bucketNumber = request.form.get('bucketNumber')
    way = request.form.get('way')
    exclude_list = request.form.get('excludeList', '')
    selected_washers = request.form.get('selectedWashers', '')
    snatch_all = request.form.get('snatchAll', 'false').lower() == 'true'
    snatch_mode = request.form.get('snatchMode', 'available')

    if not all([token, bucketNumber, way]):
        return jsonify(success=False, msg='请填写所有字段')

    excluded_numbers = [int(x.strip()) for x in exclude_list.split(',') if x.strip().isdigit()]
    selected_numbers = [int(x.strip()) for x in selected_washers.split(',') if x.strip().isdigit()] if selected_washers else []

    # 用于防止对坏机器死循环抢单 (记录 washId -> 连续失败次数)
    failure_counts = {} 

    print(f"开始抢单任务: 模式={snatch_mode}, 指定机器={selected_numbers}")

    while True:
        try:
            washers_msg = get_washers(token)
            if not washers_msg['success']:
                print(f"查询失败: {washers_msg.get('msg')}")
                time.sleep(2)
                continue
            
            washers = washers_msg['data']
            if not washers:
                time.sleep(2)
                continue

            # 1. 筛选目标机器
            target_washers = []
            for washer in washers:
                if washer['washroomNumber'] in excluded_numbers:
                    continue
                if not snatch_all and selected_numbers:
                    if washer['washroomNumber'] not in selected_numbers:
                        continue
                target_washers.append(washer)

            # 2. 检查可用机器 (优先处理)
            available_targets = [w for w in target_washers if w['stateName'] == '可用']
            
            if available_targets:
                for washer in available_targets:
                    w_id = washer['washId']
                    
                    # 简易熔断：如果这台机器连续失败超过5次，本次循环跳过，避免死刷
                    if failure_counts.get(w_id, 0) > 5:
                        print(f"机器 {washer['washroomNumber']} 连续失败多次，暂时跳过...")
                        continue

                    # 【修正点1】根据当前机器动态获取 channel
                    # 假设 washRoomId 1799 是2号楼(channel 2)，其他是3号楼(channel 3)
                    # 你需要根据实际业务确认这个映射关系
                    current_channel = 2 if washer.get('washRoomId') == 1799 else 3
                    
                    print(f"发现可用: {washer['washAllInfo']} (Channel {current_channel})，尝试下单...")
                    
                    start_time = time.time()
                    order_msg = grab_orders(w_id, token, bucketNumber, channel=current_channel, way=way)
                    end_time = time.time()
                    
                    if order_msg['success']:
                        return jsonify(
                            success=True,
                            msg=f"{washer['washAllInfo']} 抢单成功！耗时 {end_time - start_time:.2f}s",
                            order=order_msg['data']
                        )
                    else:
                        # 记录失败次数
                        failure_counts[w_id] = failure_counts.get(w_id, 0) + 1
                        print(f"抢单失败: {order_msg.get('msg')}")
                
                # 如果有可用机器但没成功，极速重试 (0.2秒)
                time.sleep(0.2)
                continue
            else:
                # 既然没有可用机器，重置失败计数器，给“坏机器”复活机会（万一修好了呢）
                failure_counts = {}

            # 3. 等待逻辑
            if snatch_mode == 'available':
                print("无可用机器，轮询中...")
                time.sleep(2) # 没必要太快，2秒一次
                continue

            if snatch_mode == 'all':
                running_targets = [w for w in target_washers if w['remainTime'] > 0]
                
                if not running_targets:
                    print("暂无目标机器，等待中...")
                    time.sleep(3)
                    continue

                min_remain_time = min([w['remainTime'] for w in running_targets])
                
                # 【修正点2】优化等待时间逻辑
                if min_remain_time > 3:
                    # 还早，睡久点（防止 API 限流）
                    sleep_t = 10 
                    print(f"最近机器剩余 {min_remain_time} 分钟，休眠 {sleep_t} 秒...")
                    time.sleep(sleep_t)
                elif min_remain_time > 1:
                    # 快好了，稍快一点
                    print(f"即将完成 (剩 {min_remain_time} 分钟)，监控中...")
                    time.sleep(2)
                else:
                    # 【修正点3】最后1分钟，进入“疯狗模式”，缩短间隔
                    print(f"⚠️ 剩余不足1分钟，极速抢单模式开启！")
                    time.sleep(1) 

        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)
            
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8090, debug=False) 