#!/usr/bin/env python3
"""Laboratório de CURVAS do AUTO DJ (sem áudio): mede, nas curvas de automação, quantas batidas as duas músicas ficam audíveis
(>= 50% na curva MIXAGEM do motor) sem filtro em nenhuma. Antiga (3.7.191) x nova (MixRules.proFrame). Não substitui ouvir."""
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def ramp(tb,a,b): return (1.0 if tb>=b else 0.0) if b<=a else sm((tb-a)/(b-a))
def g(xf): return min(1,2*(1-xf)), min(1,2*xf)
def new(tb,beats,sb):
    steps=max(1,int(sb/4)); i=min(steps-1,int(tb/4))
    xf = 0.55*(i+sm(tb-4*i))/steps if tb<sb else 0.55+0.45*ramp(tb,sb,beats-1)
    return xf, 0.5+0.12*ramp(tb,0,sb)+0.30*ramp(tb,sb,beats), 0.15+0.35*ramp(tb,0,sb*0.9)
def old(tb,beats,sb): return sm(tb/beats),0.5,0.5
for beats in (16,32,64):
    r=[]
    for f in (old,new):
        sb=round(beats/8)*4; c=0; tb=0.0
        while tb<=beats:
            xf,of,inf=f(tb,beats,sb); go,gi=g(xf)
            if go>=0.5 and gi>=0.5 and abs(of-0.5)<0.05 and abs(inf-0.5)<0.05: c+=1
            tb+=0.25
        r.append(c/4)
    print(f"{beats} batidas: antiga {r[0]:.2f} · nova {r[1]:.2f} batidas com as duas abertas sem filtro")
