import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
# A and C keep the camera stored in the scene (built by pipeline/v3/build3.py)
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b))
A=dict(blend='v3/shotA.blend',N=72); C=dict(blend='v3/shotC.blend',N=108)
SHOTS=dict(A=A,C=C,B=dict(blend='v3/shotB.blend',N=60),
 X=dict(A,cam=lambda f,u:((.9-.5*u,-6.3+.7*u,.62),(-.62+.55*u,0,.40),43,(-.6+.5*u,0,.7),.42)),
 Y=dict(C,cam=lambda f,u:((-1.08+3.35*u+2.55,-2.75,1.05),(-1.08+3.35*u-.42,-.03,.98),36,(-1.08+3.35*u,-.3,1.4),.40)))
Q_=path('v3/perf_C.npz','Luna'); B_=path('v3/perf_C.npz')
class Both:      # between the two of them
    face=staticmethod(Q_.face)
    def __call__(s,f): return .55*Q_(f)+.45*B_(f)
W_c=orbit(Both(),30,4.0,up=.12,drop=.50,lens=40,fs=1.)
SHOTS['W']=dict(C,cam=W_c)      # added close-up
