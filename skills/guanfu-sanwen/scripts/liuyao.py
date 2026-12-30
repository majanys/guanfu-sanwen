#!/usr/bin/env python3
"""六爻起卦与装卦(京房纳甲)。只输出卦面事实与旺衰因素。
用法: liuyao.py --topic 工作 [--sex 女] [--coins 787986] [--at "2026-12-30 10:00"]
--coins 自初爻到上爻六个数: 6老阴 7少阳 8少阴 9老阳;省略则用系统随机数模拟三枚铜钱。"""
import argparse, json, os, secrets, sys
from datetime import datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vendor'))
from lunar_python import Solar
G='甲乙丙丁戊己庚辛壬癸'; Z='子丑寅卯辰巳午未申酉戌亥'; WZ=dict(zip(Z,'水土木木土火火土金金土水')); CYC='木火土金水'
T={'乾':'111','兑':'110','离':'101','震':'100','巽':'011','坎':'010','艮':'001','坤':'000'}; R={v:k for k,v in T.items()}   # 自下而上
XIANG=dict(zip(T,'天泽火雷风水山地')); WX=dict(zip(T,'金金火木木水土土'))
NJ={'乾':('甲子寅辰','壬午申戌'),'坎':('戊寅辰午','戊申戌子'),'艮':('丙辰午申','丙戌子寅'),'震':('庚子寅辰','庚午申戌'),'巽':('辛丑亥酉','辛未巳卯'),'离':('己卯丑亥','己酉未巳'),'坤':('乙未巳卯','癸丑亥酉'),'兑':('丁巳卯丑','丁亥酉未')}
ORD='乾兑离震巽坎艮坤'
NAME={'乾':'乾为天 天泽履 天火同人 天雷无妄 天风姤 天水讼 天山遁 天地否','兑':'泽天夬 兑为泽 泽火革 泽雷随 泽风大过 泽水困 泽山咸 泽地萃','离':'火天大有 火泽睽 离为火 火雷噬嗑 火风鼎 火水未济 火山旅 火地晋','震':'雷天大壮 雷泽归妹 雷火丰 震为雷 雷风恒 雷水解 雷山小过 雷地豫','巽':'风天小畜 风泽中孚 风火家人 风雷益 巽为风 风水涣 风山渐 风地观','坎':'水天需 水泽节 水火既济 水雷屯 水风井 坎为水 水山蹇 水地比','艮':'山天大畜 山泽损 山火贲 山雷颐 山风蛊 山水蒙 艮为山 山地剥','坤':'地天泰 地泽临 地火明夷 地雷复 地风升 地水师 地山谦 坤为地'}
NAME={u:dict(zip(ORD,s.split())) for u,s in NAME.items()}
flip=lambda b,ix:''.join(str(1-int(c)) if i in ix else c for i,c in enumerate(b))
PAL={}
for t,b in T.items():
    p=b+b
    for ix,shi,k in [((),6,'本宫'),((0,),1,'一世'),((0,1),2,'二世'),((0,1,2),3,'三世'),((0,1,2,3),4,'四世'),((0,1,2,3,4),5,'五世'),((0,1,2,4),4,'游魂'),((4,),3,'归魂')]: PAL[flip(p,ix)]=(t,shi,k)
def zhi(b): lo,up=R[b[:3]],R[b[3:]]; a,c=NJ[lo][0],NJ[up][1]; return [a[0]+x for x in a[1:]]+[c[0]+x for x in c[1:]]
def name(b): return NAME[R[b[3:]]][R[b[:3]]]
def qin(pe,e): return ['兄弟','子孙','妻财','官鬼','父母'][(CYC.index(e)-CYC.index(pe))%5]
chong=lambda z:Z[(Z.index(z)+6)%12]
HE=dict(zip('子丑寅亥卯戌辰酉巳申午未','丑子亥寅戌卯酉辰申巳未午'))
def rel(src,dst):   # src 对 dst
    d=(CYC.index(WZ[dst])-CYC.index(WZ[src]))%5
    return ['同气','生','克','被克','被生'][d]
TOPIC={'流年':(['世'],'以世爻看自己'),'工作':(['官鬼'],'官鬼为职位,父母为文书合同'),'副业创业':(['妻财','子孙'],'妻财为收益,子孙为财源'),'财运':(['妻财'],'妻财为钱,兄弟为耗财'),'投资':(['妻财'],'只看心态与风险,不作买卖依据'),'方向':(['世','官鬼'],'以八字为主,卦为辅'),'IP':(['子孙','妻财'],'子孙为创作,妻财为变现'),'感情':(['应'],'应爻为对方'),'孩子工作':(['子孙'],'子孙为孩子,父母代问'),'孩子感情':(['子孙'],'子孙为孩子,仅限成年子女'),'学业':(['父母'],'父母为文书成绩')}
def situation(L,shi,mv,focus,kind,kong):
    """由卦面判断问事人的处境,供选经文用。规则固定,不参与概率。"""
    w=L[shi-1]; md=lambda x:x.startswith(('月建','日辰','临','月破','旬空'))
    strong=sum(map(md,w['有利因素']))>sum(map(md,w['不利因素'])); out=[]
    att=[j for j in mv if j+1!=shi and rel(L[j]['纳甲'][1],w['纳甲'][1])=='克']
    weak=lambda l:any(k in b for b in l['不利因素'] for k in('化退','化空','月破','日辰','回头克'))
    fade=[k for k in('化退','化冲','回头克') if k in w['不利因素']]
    if att: out.append(('受压','、'.join(f'{j+1}爻' for j in att)+'发动克世'))
    if att and all(weak(L[j]) for j in att): out.append(('压力将缓','来克之爻自身受制或化退'))
    if shi-1 in mv: out.append(('盛极','世爻旺而'+'、'.join(fade)) if strong and fade else ('转折','世爻发动'))
    if any('伏神' in x or all('旬空' in L[i-1]['不利因素'] for i in x['所在爻']) for x in focus): out.append(('未现','用神伏藏或旬空'))
    if not strong: out.append(('蓄势','世爻不旺'))
    if any(L[j]['六亲']=='兄弟' for j in mv): out.append(('争执','兄弟爻发动'))
    if kind in('归魂','游魂'): out.append(({'归魂':'归返','游魂':'徘徊'}[kind],kind+'卦'))
    if not mv: out.append(('静守','六爻皆静'))
    if strong and not att and not fade: out.append(('得势','世爻得月日之助'))
    return [{'处境':a,'依据':b} for a,b in out[:3]]
def main():
    a=argparse.ArgumentParser(); a.add_argument('--topic',required=True,choices=TOPIC); a.add_argument('--coins'); a.add_argument('--at'); a=a.parse_args()
    if a.coins and (len(a.coins)!=6 or set(a.coins)-set('6789')): sys.exit('--coins 必须是六位数字,每位为 6/7/8/9,自初爻到上爻')
    c=[int(x) for x in a.coins] if a.coins else [sum(secrets.choice((2,3)) for _ in range(3)) for _ in range(6)]
    now=datetime.strptime(a.at,'%Y-%m-%d %H:%M') if a.at else datetime.now()
    e=Solar.fromYmdHms(now.year,now.month,now.day,now.hour,now.minute,0).getLunar().getEightChar(); e.setSect(2)
    mz,dg,kong=e.getMonth()[1],e.getDay(),e.getDayXunKong()
    b=''.join('1' if x in(7,9) else '0' for x in c); mv=[i for i,x in enumerate(c) if x in(6,9)]; b2=flip(b,mv)
    pal,shi,kind=PAL[b]; ying=(shi+2)%6+1; pe=WX[pal]; Z1,Z2=zhi(b),zhi(b2); god='青龙 朱雀 勾陈 螣蛇 白虎 玄武'.split(); g0=[0,0,1,1,2,3,4,4,5,5][G.index(dg[0])]
    L=[]
    for i in range(6):
        gz=Z1[i]; z=gz[1]; good=[];bad=[]
        for nm,s in(('月建',mz),('日辰',dg[1])):
            r=rel(s,z)
            if s==z: good.append(f'临{nm}{s}')
            elif s==chong(z): bad.append(('月破' if nm=='月建' else '日冲(旺则暗动,衰则日破)')+s)
            elif r=='生': good.append(f'{nm}{s}生')
            elif r=='同气': good.append(f'{nm}{s}同气')
            elif r=='克': bad.append(f'{nm}{s}克')
            if s==HE[z]: good.append(f'{nm}{s}合')
        if z in kong: bad.append('旬空')
        for j in mv:
            if j!=i:
                r=rel(Z1[j][1],z)
                if r=='生': good.append(f'{j+1}爻动来生')
                if r=='克': bad.append(f'{j+1}爻动来克')
        ln={'爻':i+1,'阴阳':'阳' if b[i]=='1' else '阴','纳甲':gz+WZ[z],'六亲':qin(pe,WZ[z]),'六神':god[(g0+i)%6],'世应':'世' if i+1==shi else '应' if i+1==ying else ''}
        if i in mv:
            t=Z2[i][1]; r=rel(t,z); tag=[]
            if r=='生': good.append('回头生'); 
            if r=='克': bad.append('回头克')
            if t==chong(z): bad.append('化冲')
            if t in kong: bad.append('化空')
            if (z,t) in {('寅','卯'),('巳','午'),('申','酉'),('亥','子'),('丑','辰'),('辰','未'),('未','戌'),('戌','丑')}: good.append('化进')
            if (t,z) in {('寅','卯'),('巳','午'),('申','酉'),('亥','子'),('丑','辰'),('辰','未'),('未','戌'),('戌','丑')}: bad.append('化退')
            ln['动变']=f'动→{Z2[i]}{WZ[t]} {qin(pe,WZ[t])}'
        ln['有利因素']=good; ln['不利因素']=bad; L.append(ln)
    ys,note=TOPIC[a.topic]; focus=[]; pure=zhi(T[pal]*2)
    for y in ys:
        m=[l for l in L if l['世应']==y or l['六亲']==y]
        if m: focus.append({'用神':y,'所在爻':[l['爻'] for l in m]})
        else: focus.append({'用神':y,'伏神':[f'{i+1}爻下伏{x}{WZ[x[1]]}' for i,x in enumerate(pure) if qin(pe,WZ[x[1]])==y],'说明':'用神不上卦'})
    print(json.dumps({'题目类型':a.topic,'起卦时间':now.strftime('%Y-%m-%d %H:%M'),'铜钱记录':''.join(map(str,c)),'来源':'用户摇卦' if a.coins else '系统随机','月建':mz,'日辰':dg,'旬空':kong,'本卦':name(b),'变卦':name(b2) if mv else '无动爻','卦宫':f'{pal}宫{kind} 属{pe}','用神说明':note,'用神':focus,'处境':situation(L,shi,mv,focus,kind,kong),'六爻_自初至上':L},ensure_ascii=False,indent=1))
if __name__=='__main__': main()
