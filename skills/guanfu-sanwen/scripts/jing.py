#!/usr/bin/env python3
"""按处境与题目取《道德经》《庄子》候选句;或核对一句原文是否在库中。
用法: jing.py --states 受压,归返 [--topic 工作]   |   jing.py --verify "和其光，同其尘" """
import argparse, json, os, re, sys
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','references','jing.json'),encoding='utf-8'))
a=argparse.ArgumentParser(); a.add_argument('--states',default=''); a.add_argument('--topic',default=''); a.add_argument('--verify'); a=a.parse_args()
n=lambda s:re.sub(r'[^\u4e00-\u9fff]','',s)
if a.verify:
    if not n(a.verify): sys.exit('请给出中文原文')
    m=[f"《{'道德经' if q['书']=='老子' else '庄子'}》{q['篇章']}：{q['原文']}" for q in D['句子'] if n(a.verify) in n(q['原文'])]
    print('\n'.join(dict.fromkeys(m)) or '不在已核对的句库中:不要当作原文引用,除非另行查证'); sys.exit()
st=[x for x in re.split('[,，]',a.states) if x]
bad=[x for x in st if x not in D['处境']]
if bad or not(st or a.topic): sys.exit('处境只能是: '+'、'.join(D['处境']))
out=[{'处境':x,**D['处境'][x],'候选':[{k:v for k,v in q.items() if k!='处境'} for q in D['句子'] if q['处境']==x]} for x in st]
t=[{k:v for k,v in q.items() if k!='处境'} for q in D['句子'] if q['处境']=='题:'+a.topic]
if t: out.append({'题目':a.topic,'候选':t})
print(json.dumps(out,ensure_ascii=False,indent=1))
