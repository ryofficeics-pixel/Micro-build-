"""Ep 54: two equal paper helicopters are let go together 78 cm up, one with its wings folded shut. The open one starts to spin by itself and comes down softly. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); REL=-38; BL=1.42; LB=2.0; Z0=_S['H']*25+BL; XO,XS,YY=1.05,-1.35,.45; N=250; CONE=math.radians(7); PIT=_S['PITCH']
who=dict(Bob=('ep005:K',(-2.60,-1.25,0,-45),0),Luna=('ep009:U',(2.75,-1.25,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
O_,C_=_S['drop'](N+70,True),_S['drop'](N+70,False); LO,LC=[int(np.argmax(q[:,0]<=-_S['H']+1e-9)) for q in(O_,C_)]
def topple(f,l,end): t=max(0.,f-l-4)/22.; return end*min(1.,t*t)-(0 if t<1 else .035*end*abs(math.sin((t-1)*7))*math.exp(-(t-1)*3))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('paper',(.92,.90,.85),rough=.85); rd=K.mat('paperred',(.80,.07,.05),rough=.8); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1)
    def heli(n,shut):
        """origin = lower tip of the body, so that landing and leaning turn about it"""
        P=[]; w=.375; c=_S['CH']*25
        P.append(K.mesh(n+'body',[(-w,0,BL),(w,0,BL),(w,0,BL-.42),(-w,0,BL-.42),(-.17,0,BL-.55),(.17,0,BL-.55),(.17,0,0),(-.17,0,0)],[(0,1,2,3),(3,2,5,4),(4,5,6,7)],wt,False)); P.append(K.mesh(n+'flap',[(-.17,-.012,BL-.60),(.0,-.016,BL-.60),(.0,-.016,.02),(-.17,-.012,.02)],[(0,1,2,3)],wt,False))
        for d in(-1,1):
            V=[]; F=[]
            for i in range(9):
                s=i/8*LB
                for q in(0,1):
                    if shut: V.append((d*.012+d*.05*math.sin(i/8*3.1)*.6,0,0)); V[-1]=(d*(q*w),d*(.012+.05*math.sin(i/8*3.1)),BL+s)
                    else: a=(q-.5)*c; V.append((0,0,0)); V[-1]=(d*(c/2*.0+w/2)+d*a*math.cos(PIT)*.9, d*s*math.cos(CONE), BL+s*math.sin(CONE)+a*math.sin(PIT)*min(1,s*3))
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]; o=K.mesh(f'{n}wing{d}',V,F,wt); o.data.materials.append(rd); o.data.polygons.foreach_set('material_index',[1 if i in(5,6,7) or i==2 else 0 for i in range(8)]); P.append(o)
        for o in P: md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.007
        q=[(-.10,.30),(-.10,.02),(-.07,-.05),(.07,-.05),(.10,.02),(.10,.42),(.07,.50),(-.03,.50),(-.06,.44),(-.06,.10)]; P.append(K.tube(n+'clip',[(x,-.022 if i<5 else .022,z) for i,(x,z) in enumerate(q)],.013,st,8)); return P
    A,B=heli('open',0),heli('shut',1)
    for f in TT:
        k=max(0,f-REL); z,ph=O_[k,0]*25,O_[k,1]; a=topple(k,LO,math.atan2(BL,LB*.98)*.98)
        for o in A: o.rotation_mode='XYZ'; M=K.M.Translation((XO,YY,Z0-BL+z+.05))@K.M.Rotation(ph+.6,4,'Z')@K.M.Rotation(a,4,'X'); o.matrix_world=M; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        z=C_[k,0]*25; a=topple(k,LC,math.radians(89))
        for o in B: o.rotation_mode='XYZ'; o.matrix_world=K.M.Translation((XS,YY,Z0-BL+z+.05))@K.M.Rotation(.35,4,'Z')@K.M.Rotation(-a,4,'X'); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)

def faces(G,shot): watch(G,REL+LC+4,True)
if __name__=='__main__': print('start height',round(Z0,2),'lands: open',REL+LO,'shut',REL+LC,'touch-down speed',O_[LO-1,2].round(2),C_[LC-1,2].round(2),'turns',round(O_[LO,1]/6.283,1))
