import sys, itertools, math
from net import *
from tvtorus.qgroup import SU2k   # only the repository 6j
KMAX = int(sys.argv[1])
E = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
pos = {0:(0,10),1:(-9,-5),2:(9,-5),3:(0.3,0.2)}
def adm(k,a,b,c): return (a+b+c)%2==0 and a<=b+c and b<=a+c and c<=a+b and a+b+c<=2*k
def F2(T,a,b,c):
    s=(a+b+c)//2
    return (-1)**s*T.qf(s+1)*T.qf(s-a)*T.qf(s-b)*T.qf(s-c)/(T.qf(a)*T.qf(b)*T.qf(c))
def F3(T,lab):
    faces=[[frozenset((v,u)) for u in range(4) if u!=v] for v in range(4)]
    a=[sum(lab[e] for e in f)//2 for f in faces]
    tot=sum(lab.values())
    opp=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
    b=[(tot-lab[frozenset(x)]-lab[frozenset(y)])//2 for x,y in opp]
    num=1.0
    for bj in b:
        for ai in a: num*=T.qf(bj-ai)
    for v in lab.values(): num/=T.qf(v)
    S=0.0
    for z in range(max(a),min(b)+1):
        t=(-1)**z*T.qf(z+1)
        for ai in a: t/=T.qf(z-ai)
        for bj in b: t/=T.qf(bj-z)
        S+=t
    return num*S, faces
for k in range(1,KMAX+1):
    S6 = SU2k(k)
    for Aexp in (1, 1+2*(k+2)):
        T=TL(k,Aexp)
        worst=dict(F3=0,F3mirror=0,tau=0,F2=0,pair=0,control_noPlanar=0,control_absroot=0)
        n=0
        for labs in itertools.product(range(k+1),repeat=6):
            lab={frozenset(e):x for e,x in zip(E,labs)}
            faces=[[lab[frozenset((v,u))] for u in range(4) if u!=v] for v in range(4)]
            if not all(adm(k,*f) for f in faces): continue
            n+=1
            rot=rotations(pos,E)
            val=evaluate(T,rot,lab)
            mv=evaluate(T,rotations(pos,E,True),lab)
            f3,_=F3(T,lab)
            worst['F3']=max(worst['F3'],abs(val-f3)); worst['F3mirror']=max(worst['F3mirror'],abs(mv-f3))
            bad=dict(rot); bad[3]=bad[3][::-1]
            worst['control_noPlanar']=max(worst['control_noPlanar'],abs(evaluate(T,bad,lab)-f3))
            den=1; den2=1
            for f in faces:
                th=F2(T,*f); s=sum(f)//2
                den*=(1j**s)*abs(th)**0.5; den2*=abs(th)**0.5
            # repository symbol {a b i; c d j} with faces (abi),(icd),(bcj),(adj) = vertices 0,1,2,3
            e=lambda u,v: lab[frozenset((u,v))]
            i,a,b,c,d,j = e(0,1),e(0,2),e(0,3),e(1,2),e(1,3),e(2,3)
            # vertex0={i,a,b}, vertex1={i,c,d}, vertex2={a,c,j}, vertex3={b,d,j}
            A_,B_,C_,D_ = a,b,d,c   # faces (A B i),(i C D),(B C j),(A D j)
            assert sorted([A_,B_,i])==sorted([i,a,b]) and sorted([i,C_,D_])==sorted([i,c,d])
            sym=S6.sixj(A_,B_,i,C_,D_,j)
            tau=(1j)**(-(sum(labs)))*sym
            worst['tau']=max(worst['tau'],abs(val/den-tau))
            worst['control_absroot']=max(worst['control_absroot'],abs(val/den2-tau))
        for f in itertools.product(range(k+1),repeat=3):
            if not adm(k,*f): continue
            a,b,c=f
            rot={0:[1,1,1]}
            # theta: two vertices, mirror cyclic orders
            st={frozenset():1.0}
            for v in (0,1):
                for x,m in enumerate(f): st=T.prod(st,T.box((v,x),m))
            kk=internal(a,b,c)
            for v,order in ((0,(0,1,2)),(1,(2,1,0))):
                cols=[f[o] for o in order]; k3=internal(*cols); pairs=[]
                for (x,y,n_) in ((0,1,k3[0]),(1,2,k3[1]),(2,0,k3[2])):
                    for t in range(n_): pairs.append((((v,order[x]),'b',cols[x]-1-t),((v,order[y]),'b',t)))
                st=T.glue(st,pairs)
            for x,m in enumerate(f): st=T.glue(st,[(((0,x),'t',t),((1,x),'t',m-1-t)) for t in range(m)])
            th=st.get(frozenset(),0); s=(a+b+c)//2
            worst['F2']=max(worst['F2'],abs(th-F2(T,*f)))
            worst['pair']=max(worst['pair'],abs(th/(1j**s*abs(F2(T,*f))**0.5)**2-1))
        print(k,Aexp,'tets',n,' '.join(f'{x}={y:.1e}' for x,y in worst.items()),flush=True)
