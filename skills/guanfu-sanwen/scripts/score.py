#!/usr/bin/env python3
"""给到期的预测打分。输入 JSON 数组文件: [{"id":"1","probability":60,"baseline":50,"result":true}, ...]
result: true 发生 / false 未发生 / null 未到期。分数为 Brier,越低越好。"""
import json, sys
if len(sys.argv)!=2: sys.exit('用法: score.py 预测记录.json')
d=[x for x in json.load(open(sys.argv[1],encoding='utf-8')) if x.get('result') is not None]
if not d: sys.exit('还没有到期并有结果的预测')
for x in d:
    if not(0<=x['probability']<=100 and 0<=x['baseline']<=100): sys.exit(f"概率须在0到100之间: {x.get('id')}")
br=lambda k:sum((x[k]/100-x['result'])**2 for x in d)/len(d)
p,b=br('probability'),br('baseline')
print(f'已验证 {len(d)} 条 | 本方法误差 {p:.3f} | 只用基准率的误差 {b:.3f}')
print('样本不足30条,只能看趋势,不能下结论' if len(d)<30 else ('优于基准率' if p<b else '没有优于基准率,应把命盘与卦象的权重降为0'))
