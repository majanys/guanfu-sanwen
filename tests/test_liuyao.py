import sys,json,subprocess,random,itertools
import os;S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','skills','guanfu-sanwen','scripts','');sys.path.insert(0,S)
import liuyao as L
assert len(L.PAL)==64 and len({L.name(b) for b in L.PAL})==64
from collections import Counter
assert set(Counter(v[0] for v in L.PAL.values()).values())=={8}
# 独立算法: 寻世诀 + 认宫诀
def xun(b):
    a,c=b[:3],b[3:];same=[a[i]==c[i] for i in range(3)]   # 地人天
    k=tuple(same)
    shi={(1,1,1):6,(0,1,1):1,(0,0,1):2,(0,0,0):3,(1,0,0):4,(1,1,0):5,(0,1,0):4,(1,0,1):3}[tuple(map(int,k))]
    opp=''.join('10'[int(x)] for x in a)
    if k==(0,1,0): pal=opp          # 游魂 内变宫
    elif k==(1,0,1): pal=a          # 归魂 内卦本宫
    elif shi in(1,2,3,6): pal=c
    else: pal=opp
    return L.R[pal],shi
for b,(p,s,k) in L.PAL.items(): assert xun(b)==(p,s),(L.name(b),xun(b),p,s)
known={'天火同人':('离',3,'归魂'),'火天大有':('乾',3,'归魂'),'地天泰':('坤',3,'三世'),'泽雷随':('震',3,'归魂'),'山雷颐':('巽',4,'游魂'),'雷山小过':('兑',4,'游魂'),'火地晋':('乾',4,'游魂'),'地水师':('坎',3,'归魂'),'天水讼':('离',4,'游魂'),'水火既济':('坎',3,'三世'),'火水未济':('离',3,'三世')}
nm={L.name(b):v for b,v in L.PAL.items()}
for k,v in known.items(): assert nm[k]==v,(k,nm[k])
# 纳支独立推导: 阳卦顺行隔位, 阴卦逆行隔位
st={'乾':'子','震':'子','坎':'寅','艮':'辰','坤':'未','巽':'丑','离':'卯','兑':'巳'}
for t,z in st.items():
    d=2 if t in'乾震坎艮' else -2;i=L.Z.index(z);seq=[L.Z[(i+d*n)%12] for n in range(6)]
    assert ''.join(seq)==L.NJ[t][0][1:]+L.NJ[t][1][1:],t
print('六爻: 64卦名、宫位、世应、纳支 全部一致')
ok=0
for r in range(4096//16):
    c=''.join(random.choice('6789') for _ in range(6))
    o=json.loads(subprocess.run([sys.executable,S+'liuyao.py','--topic',random.choice(list(L.TOPIC)),'--coins',c],capture_output=True,text=True,check=True).stdout);ok+=len(o['六爻_自初至上'])==6
print('随机起卦运行',ok)
