"""Settling coin (Euler's disk), 3.8 cm across: while its centre stays put, the touching point circles at W = sqrt(4 g / (R sin a)) (a = tilt from flat).
Energy 1.5 m g R sin a leaves at a rate k W^2 (rolling loss); k is fitted so that it lies flat on a chosen frame. Slow motion SLOW."""
import math,numpy as np
SLOW=4.; G=245/900/SLOW**2; R=.475; TH=.045
def run(n,a0,k,sub=40):
    a=a0; ph=0.; ps=0.; out=[]
    for f in range(n):
        out.append((a,ph,ps))
        for s in range(sub):
            if a<=.012: a=0.; continue
            W=math.sqrt(4*G/(R*math.sin(max(a,.06)))); a=max(0.,a-k*W*W/(1.5*G*R*(math.cos(a)+.15))/sub); ph+=W/sub; ps+=W*math.cos(a)/sub
    return np.array(out)
def solve(n,a0,end=None,stop=None):
    """tilt goes a0 -> end at the last frame, or lies flat at frame stop"""
    lo,hi=1e-9,1e-3
    for _ in range(40):
        k=math.sqrt(lo*hi); o=run(n,a0,k,8); fast=(o[-1,0]<end) if stop is None else (o[min(stop,n-1),0]<=0)
        lo,hi=(lo,k) if fast else (k,hi)
    return run(n,a0,math.sqrt(lo*hi))
if __name__=='__main__':
    for q in(solve(170,1.36,end=.70),solve(170,.70,stop=135)): print(np.degrees(q[::15,0]).round(0),np.degrees(np.diff(q[:,1]))[::15].round(0))
    print('circles per second, real, at 30 and 5 deg',[round(math.sqrt(4*981/(1.9*math.sin(math.radians(x))))/6.2832,1) for x in(30,5)])
