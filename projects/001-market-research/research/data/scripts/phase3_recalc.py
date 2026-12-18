import copy
W=dict(dem=.20,comp=.15,real=.25,ai=.15,prof=.10,int=.10,ext=.05)
S={ # dem comp real ai prof int ext
'G':[2.0,3.5,4.0,4.5,2.5,2.0,3.0],
'F':[3.0,3.5,3.0,2.5,3.5,4.0,3.0],
'B':[3.5,2.5,2.5,3.5,3.0,3.0,4.0],
'C':[3.5,2.5,3.0,3.5,2.5,2.0,3.5],
'D':[4.0,3.0,2.5,2.5,2.5,3.0,3.5],
'A':[4.0,3.0,1.5,2.0,3.0,5.0,4.0],
'E':[3.0,3.0,2.5,2.0,3.0,4.0,3.5],
'I':[1.5,3.5,3.5,3.5,2.5,1.5,3.0],
'H':[3.0,3.0,2.0,3.0,2.5,1.5,3.0]}
K=list(W)
w=[W[k] for k in K]
def ws(s,w=w): return sum(a*b for a,b in zip(s,w))
def table(name,sc,w=w):
    r={g:ws(v,w) for g,v in sc.items()}
    order=sorted(r,key=lambda g:-r[g])
    rank={}
    for g in r: rank[g]=1+sum(1 for h in r if r[h]>r[g]+1e-9)
    print(name, ' '.join(f"{g}={r[g]:.3f}({rank[g]})" for g in 'GFBCDAEIH'), '| top3:',''.join(order[:3]))
    return r
def mod(f):
    sc=copy.deepcopy(S); f(sc); return sc
base=table('base',S)
def ai_limit(sc):
    for g in 'DEFA': sc[g][2]-=.5; sc[g][3]-=.5
table('AIlimit',mod(ai_limit))
def neutral(sc):
    for g in sc: sc[g][5]=3.0
table('neutral',mod(neutral))
def s2(sc):
    for g in 'DF': sc[g][2]+=.5; sc[g][4]-=.5
table('S2',mod(s2))
def t(d):
    def f(sc):
        for g in sc: sc[g][2]=min(5,max(1,sc[g][2]+d))
    return f
table('T5',mod(t(-1)));table('T20',mod(t(1)))
table('T5(-0.5)',mod(t(-.5)))
# pre-exposure axis: weights*0.9 + 0.1
pre=dict(B=4,C=4,D=4,E=3.5,A=3,F=3,H=3,I=3,G=2.5)
sc=copy.deepcopy(S)
for g in sc: sc[g]=sc[g]+[pre[g]]
w9=[x*.9 for x in w]+[.1]
table('preexp',sc,w9)
def comp(d):
    def f(sc):
        for g in 'BCDGH': sc[g][1]+=d
    return f
table('surge-0.5',mod(comp(-.5)));table('surge-1.0',mod(comp(-1)));table('surge+0.5',mod(comp(.5)))
# axes
for g,v in S.items():
    mk=(v[0]*20+v[1]*15+v[4]*10)/45; pr=(v[2]*25+v[3]*15)/40
    print(g,f"market={mk:.2f} prod={pr:.2f}")
# A-lite
print('A-lite', ws(S['A'])+0.25-0.10, ws(S['A'])+0.125-0.10)
# interest-axis neutral table 4.5
print('---- extras')
def t5c(sc):
    for g in 'CEDBHA': sc[g][2]=max(1,sc[g][2]-.5)
table('T5 intended(-0.5 for C,E,D,B,H,A only)',mod(t5c))
def t5d(sc):
    for g in 'CEDBHA': sc[g][2]=max(1,sc[g][2]-.5)
    sc['F'][2]-=0
table('T5 (-0.5 all, 04 4.3 unit)',mod(t(-.5)))
import numpy as np
r=[S[g][2] for g in S]; a=[S[g][3] for g in S]
print('corr real/ai (9)',np.corrcoef(r,a)[0,1])
r8=[S[g][2] for g in 'ABCDEFGH']; a8=[S[g][3] for g in 'ABCDEFGH']; print('corr 8',np.corrcoef(r8,a8)[0,1])
# AI weight halved, rest renormalized proportionally
w2=w[:]; i=K.index('ai'); w2[i]=.075; tot=sum(w2); w2=[x/tot for x in w2]
table('AI weight 7.5% renorm',S,w2)
w3=w[:]; w3[i]=0; tot=sum(w3); w3=[x/tot for x in w3]
table('AI weight 0 renorm',S,w3)
# production axis weight needed for G to lose #1: find
for p in [0.40,0.35,0.30,0.25,0.20]:
    # scale production weights (real, ai) to total p, others scale to 1-p
    ww=[W['dem'],W['comp'],W['real'],W['ai'],W['prof'],W['int'],W['ext']]
    prod=ww[2]+ww[3]; oth=1-prod
    ww2=[x*(1-p)/oth if j not in (2,3) else x*p/prod for j,x in enumerate(ww)]
    table(f'prod axis {p:.2f}',S,ww2)
# D S3 35% -> comp
def dS3(sc):
    sc['D'][1]=2.5
table('D comp 2.5 (S3 35%)',mod(dS3))
# A-lite
for rl in (2.0,2.5):
    sc=mod(lambda s:None); sc['A']=sc['A'][:]; sc['A'][2]=rl; sc['A'][0]=3.5
    table(f'A-lite real={rl} dem3.5',sc)
# E AI 2.5 / 3.0
for v in (2.5,3.0):
    sc=mod(lambda s:None); sc['E'][3]=v; table(f'E AI={v}',sc)
# I check
