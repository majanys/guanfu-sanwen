#!/usr/bin/env python3
"""八字排盘 + 流年触发表 + 盲测年份。只输出事实与规则命中,不下断语。
用法: chart.py --birth "1990-05-20 08:30" --sex 女 --lon 116.4 [--tz Asia/Shanghai] [--years 2027-2030] [--now 2026]
时辰未知: 加 --no-hour。没有经度: 省略 --lon,按钟表时间排。"""
import argparse, json, math, os, random, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vendor'))
from lunar_python import Solar
from zoneinfo import ZoneInfo

G='甲乙丙丁戊己庚辛壬癸'; Z='子丑寅卯辰巳午未申酉戌亥'
WG=dict(zip(G,'木木火火土土金金水水')); WZ=dict(zip(Z,'水土木木土火火土金金土水'))
CANG={'子':'癸','丑':'己癸辛','寅':'甲丙戊','卯':'乙','辰':'戊乙癸','巳':'丙庚戊','午':'丁己','未':'己丁乙','申':'庚壬戊','酉':'辛','戌':'戊辛丁','亥':'壬甲'}
CYC='木火土金水'
HE=dict(zip('子丑寅亥卯戌辰酉巳申午未','丑子亥寅戌卯酉辰申巳未午'))
GHE={frozenset(p) for p in ('甲己','乙庚','丙辛','丁壬','戊癸')}
SX=[set('寅巳申'),set('丑戌未')]; SH=[('申子辰','水'),('亥卯未','木'),('寅午戌','火'),('巳酉丑','金')]
chong=lambda z:Z[(Z.index(z)+6)%12]
def shen(day,g):
    d=(CYC.index(WG[g])-CYC.index(WG[day]))%5; same=G.index(day)%2==G.index(g)%2
    return [('比肩','劫财'),('食神','伤官'),('偏财','正财'),('七杀','正官'),('偏印','正印')][d][0 if same else 1]
def eot(dt):
    b=2*math.pi*(dt.timetuple().tm_yday-81)/364
    return 9.87*math.sin(2*b)-7.53*math.cos(b)-1.5*math.sin(b)
def sol(dt): return Solar.fromYmdHms(dt.year,dt.month,dt.day,dt.hour,dt.minute,dt.second)
def hits(gz,pillars,dayun):
    g,z=gz; out=[]; score=0
    w={'年':1,'月':2,'日':3,'时':2}
    for n,p in pillars.items():
        if z==chong(p[1]): out.append(f'{z}冲{n}支{p[1]}'); score+=w[n]+1
        if z==p[1]: out.append(f'{z}与{n}支相同(伏吟)'); score+=w[n]*.5
        if HE[z]==p[1]: out.append(f'{z}合{n}支{p[1]}'); score+=w[n]*.5
        if frozenset((g,p[0])) in GHE: out.append(f'{g}合{n}干{p[0]}'); score+=w[n]*.3
    base=[p[1] for p in pillars.values()]+([dayun[1]] if dayun else [])
    for s in SX:
        if z in s and s<=set(base)|{z} and not s<=set(base): out.append('凑齐'+''.join(sorted(s,key=Z.index))+'三刑'); score+=2
    for s,e in SH:
        if z in s and set(s)<=set(base)|{z} and not set(s)<=set(base): out.append(f'凑齐{s}三合{e}局'); score+=2
    if dayun and z==chong(dayun[1]): out.append(f'{z}冲大运{dayun[1]}'); score+=1.5
    if dayun and gz==dayun: out.append('岁运并临'); score+=2
    return out,round(score,1)
def main():
    a=argparse.ArgumentParser(); a.add_argument('--birth',required=True); a.add_argument('--sex',required=True,choices=['男','女'])
    a.add_argument('--lon',type=float); a.add_argument('--tz',default='Asia/Shanghai'); a.add_argument('--years'); a.add_argument('--now',type=int,default=datetime.now().year); a.add_argument('--no-hour',action='store_true')
    a=a.parse_args()
    try: naive=datetime.strptime(a.birth.strip(),'%Y-%m-%d' if a.no_hour and len(a.birth.strip())==10 else '%Y-%m-%d %H:%M')
    except ValueError: sys.exit('出生时间格式应为 "YYYY-MM-DD HH:MM";时辰未知时用 "YYYY-MM-DD" 加 --no-hour')
    if a.no_hour: naive=naive.replace(hour=12,minute=0)
    if a.lon is not None and not -180<=a.lon<=180: sys.exit('经度应在 -180 到 180 之间')
    try: loc=naive.replace(tzinfo=ZoneInfo(a.tz))
    except Exception: sys.exit(f'时区无法识别: {a.tz}')
    utc=loc.astimezone(timezone.utc).replace(tzinfo=None)
    bj=utc+timedelta(hours=8)                      # 节气按绝对时刻比较
    warn=[]
    dst=loc.dst() or timedelta(0)
    if dst: warn.append(f'出生时当地实行夏令时({int(dst.total_seconds()//60)}分钟),已扣除')
    if a.lon is None or a.no_hour: st=naive-dst; 
    else: st=utc+timedelta(minutes=a.lon*4+eot(utc))
    if a.lon is None and not a.no_hour: warn.append('没有出生地经度,按钟表时间排,时辰可能有误')
    ey=sol(bj).getLunar().getEightChar(); ed=sol(st).getLunar().getEightChar(); ed.setSect(2)
    P={'年':ey.getYear(),'月':ey.getMonth(),'日':ed.getDay()}
    if not a.no_hour:
        P['时']=ed.getTime()
        clock=sol(naive).getLunar().getEightChar(); clock.setSect(2)
        if clock.getTime()!=P['时']: warn.append(f'真太阳时与钟表时间落在不同时辰: 钟表时为{clock.getTime()},真太阳时为{P["时"]},应核对')
        m=(st.hour*60+st.minute+60)%120
        if min(m,120-m)<=15: warn.append('距时辰交界不足15分钟,相邻时辰也要考虑')
        if st.hour==23: warn.append('23点后出生:本程序以0点换日,另有流派23点即换日')
    day=P['日'][0]
    yun=ey.getYun(1 if a.sex=='男' else 0,2); dy=[]
    for x in yun.getDaYun()[1:10]: dy.append({'干支':x.getGanZhi(),'起':x.getStartYear(),'止':x.getEndYear(),'干十神':shen(day,x.getGanZhi()[0]),'支十神':shen(day,CANG[x.getGanZhi()[1]][0])})
    cur=lambda y:next((d['干支'] for d in dy if d['起']<=y<=d['止']),None)
    def yr(y):
        gz=G[(y-4)%10]+Z[(y-4)%12]; h,s=hits(gz,P,cur(y))
        if any(d['起']==y for d in dy): h.append('交接大运'); s=round(s+2,1)
        return {'年':y,'干支':gz,'干十神':shen(day,gz[0]),'支十神':shen(day,CANG[gz[1]][0]),'大运':cur(y),'触发':h,'触发分':s}
    cnt={k:0. for k in CYC}
    for n,p in P.items():
        cnt[WG[p[0]]]+=1
        for w,c in zip((.6,.3,.1) if len(CANG[p[1]])>1 else (1,),CANG[p[1]]): cnt[WG[c]]+=w*(2 if n=='月' else 1)
    first=max(naive.year+18,a.now-15); past=[yr(y) for y in range(first,a.now-1)]
    blind=None
    if len(past)>=6:
        r=sorted(past,key=lambda x:-x['触发分']); pick=[r[0],r[-1],r[-2]]; random.Random(a.birth+a.sex).shuffle(pick)
        blind={'问用户的年份':[p['年'] for p in pick],'命盘认为变动最大的年份_用户回答前勿透露':r[0]['年'],'瞎猜命中率':'33%,单次命中不能证明准'}
    lo,hi=([int(v) for v in a.years.split('-')]*2)[:2] if a.years else (a.now+1,a.now+4)
    print(json.dumps({'四柱':P,'日主':day+WG[day],'真太阳时':None if a.no_hour or a.lon is None else st.strftime('%Y-%m-%d %H:%M'),
     '十神':{n:{'干':'日主' if n=='日' else shen(day,p[0]),'藏干':{c:shen(day,c) for c in CANG[p[1]]}} for n,p in P.items()},
     '五行粗分_仅供参考':{k:round(v,1) for k,v in cnt.items()},'日柱空亡':ed.getDayXunKong(),'大运':dy,'流年':[yr(y) for y in range(lo,hi+1)],'盲测':blind,'提醒':warn},ensure_ascii=False,indent=1))
if __name__=='__main__': main()
