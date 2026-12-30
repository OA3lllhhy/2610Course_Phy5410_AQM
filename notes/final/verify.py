"""Independent algebra checks. Python 3 + sympy. No course files needed."""
import sympy as s
from sympy.physics.quantum import TensorProduct as kron
from sympy.physics.wigner import clebsch_gordan as cg
i, r, I, M, R = s.I, s.sqrt, s.eye, s.Matrix, s.Rational
X,Y,Z = M([[0,1],[1,0]]), M([[0,-i],[i,0]]), s.diag(1,-1)
D=[X/2,Y/2,Z/2]
def test(diff):
    if isinstance(diff,s.MatrixBase):
        assert diff.applyfunc(s.simplify).is_zero_matrix, diff
    else:
        assert s.simplify(diff)==0, diff
def spin(slot,axis,n=3):
    return kron(*[D[axis] if k==slot else I(2) for k in range(n)])
def dot(a,b,n=3):
    return sum((spin(a,k,n)*spin(b,k,n) for k in range(3)),s.zeros(2**n))
def col(*pairs):
    v=s.zeros(8,1)
    for idx,x in pairs: v[idx]=x
    return v/s.sqrt(v.dot(v))
a=col((2,1),(4,-1)); b=col((1,2),(2,-1),(4,-1)); q=col((1,1),(2,1),(4,1))
am=col((3,1),(5,-1)); bm=col((3,1),(5,1),(6,-2)); qm=col((3,1),(5,1),(6,1))
U=M.hstack(col((0,1)),q,qm,col((7,1)),a,b,am,bm)
test(U.H*U-I(8))
# Ch. 5 insert, units of hbar. Test the three labels of the two M=+1/2 doublets.
pair2=R(3,2)*I(8)+2*dot(0,1)
total2=pair2+R(3,4)*I(8)+2*(dot(0,2)+dot(1,2))
totalz=sum((spin(slot,2) for slot in range(3)),s.zeros(8))
for state, pair_ev in [(a,0),(b,2)]:
    test(pair2*state-pair_ev*state)
    test(total2*state-R(3,4)*state)
    test(totalz*state-state/2)
total4=R(3,2)*I(4)+2*dot(0,1,2)
z1,z2=spin(0,2,2),spin(1,2,2)
test(total4*z1-z1*total4-2*i*(kron(D[0],D[1])-kron(D[1],D[0])))
test(total4*(z1+z2)-(z1+z2)*total4)
ud,du=I(4)[:,1],I(4)[:,2]
test(total4*ud-(ud+du))
test(total4*du-(ud+du))
test((z1+z2)*ud)
for sign in [-1,1]:
    state=(ud+sign*du)/r(2)
    test(total4*state-(1+sign)*state)
    test((state.H*ud)[0]**2-R(1,2))
print("Ch. 5: spin labels, commutators and two-spin probabilities OK")
lower=sum((spin(j,0)-i*spin(j,1) for j in range(3)),s.zeros(8))
test(lower*b-bm);test(lower*a-am);test(lower*q-2*qm)
HH=dot(0,1)+dot(1,2)+dot(0,2)
test(U.H*HH*U-s.diag(I(4),-I(4))*R(3,4))
chi=sum((s.LeviCivita(j,k,l)*spin(0,j)*spin(1,k)*spin(2,l) for j in range(3) for k in range(3) for l in range(3)),s.zeros(8))
test(U.H*chi*U-s.diag(s.zeros(4),Y,Y)*r(3)/4)
V=spin(1,2)-spin(0,2)
P,Q=U[:,4:],U[:,:4]
test(P.H*V*P-s.diag(X,-X)/r(3))
test(-P.H*V*Q*Q.H*V*P*R(2,3)+s.diag(4,0,4,0)/9)
w=(-1+i*r(3))/2
initial=kron(M([1,1]),M([1,w]),M([1,w.conjugate()]))/r(8)
proj=Q*Q.H*initial;test(proj-(I(8)[:,0]+I(8)[:,7])/r(8))
x=s.symbols('x',real=True)
v=s.exp(-i*x)*proj+s.exp(i*x)*(initial-proj)
for j in range(3):
    test((v.H*spin(0,j)*v)[0]-((2+s.exp(2*i*x)+s.exp(-2*i*x))/8 if j==0 else 0))
for l in [1,2,3]:
    for m2 in range(-2*l+1,2*l,2):
        m=R(m2,2)
        u=r((l+m+R(1,2))/(2*l+1));v=r(1-u**2)
        for j,vals in [(l+R(1,2),(u,v)),(l-R(1,2),(-v,u))]:
            for t,y in zip([R(1,2),-R(1,2)],vals):test(cg(l,R(1,2),j,m-t,t,m)-y)
W=M([[-1,i,0],[0,0,r(2)],[1,i,0]])/r(2)
Jp=M([[0,1,0],[0,0,1],[0,0,0]])*r(2)
for j,A in enumerate([(Jp+Jp.T)/2,(Jp-Jp.T)/(2*i),s.diag(1,0,-1)]):
    test(W.H*A*W-M(3,3,lambda k,l:-i*s.LeviCivita(j,k,l)))
print("CG phases, nematic basis, triangle, scalar chirality, 120-degree state, degenerate perturbation OK")


# XXZ in the coupled basis, and the spin-1 x spin-1 CG vectors at M=0.
J,K,z=s.symbols('J K z',real=True)
W4=M.hstack(I(4)[:,0],(I(4)[:,1]+I(4)[:,2])/r(2),I(4)[:,3],(I(4)[:,1]-I(4)[:,2])/r(2))
XXZ=J*dot(0,1,2)+(K-J)*kron(Z,Z)/4
test(W4.H*XXZ*W4-s.diag(K/4,J/2-K/4,K/4,-J/2-K/4))
for j,u in [(2,M([1,2,1])/r(6)),(1,M([1,0,-1])/r(2)),(0,M([1,-1,1])/r(3))]:
    test(M([cg(1,1,j,m,-m,0) for m in [1,0,-1]])-u)
test((J*X-z*Z)**2-(J**2+z**2)*I(2))
# Algebraic checks of both three-level perturbation problems.
delta=s.Symbol('Delta',positive=True)
H3=M([[5*x,4*x,3*x],[4*x,delta,0],[3*x,0,delta]])
test(H3.charpoly(z).as_expr().subs(H3.charpoly(z).gen,z)-(z-delta)*((z-delta)*(z-5*x)-25*x*x))
Em=(delta+5*x-r((delta-5*x)**2+100*x**2))/2
test(Em.series(x,0,3).removeO()-(5*x-25*x*x/delta))
v3=M([1+i,2-i,0]);L=v3*I(3)[2,:];H0=s.diag(0,0,delta);S1=i*(L-L.H)/delta
test(S1-S1.H);test(i*(S1*H0-H0*S1)+L+L.H)
test((i*(S1*(L+L.H)-(L+L.H)*S1)/2+v3*v3.H/delta)[:2,:2])
# Oscillator and force envelopes, in units x0 = 1 and hbar*omega = 1.
a=M(10,10,lambda j,k:r(k) if j==k-1 else 0)
qop=a+a.T
for n in range(7):
    for op,expected in [(qop,-1),(qop**2,-(2*n+1))]:
        test(sum(op[n,k]**2/(n-k) for k in range(10) if k!=n)-expected)
test((qop**2)[2,0]-r(2));test((qop**3)[3,0]-r(6))
# Time-ordered double integral for several detunings including resonance, checked numerically.
import mpmath as mp
mp.mp.dps=25
for omega,drive,t in [(1.2,.5,2.0),(1.5,1.5,.9),(3.,4.,1.5)]:
    def F(u,x):
        return x if not u else mp.expm1(mp.j*u*x)/(mp.j*u)
    def G(x):
        return (F(omega+drive,x)+F(omega-drive,x))/2
    area=mp.quad(lambda y:mp.exp(mp.j*omega*y)*mp.cos(drive*y)*G(y),[0,t])
    assert abs(area-G(t)**2/2)<1e-16
print("Two-spin spectra, bright/dark sectors, oscillator shifts, and Dyson integral OK")
# Hubbard, Gram matrices, partial traces and projectors.
def fermion(m,j):
    return kron(*([Z]*j+[M([[0,1],[0,0]])]+[I(2)]*(m-j-1)))
c=[fermion(4,j) for j in range(4)]
n=[a.H*a for a in c]
hop=sum((c[j].H*c[j+2]+c[j+2].H*c[j] for j in range(2)),s.zeros(16))
U,t=s.symbols('U t',positive=True)
H=U*(n[0]*n[1]+n[2]*n[3])-t*hop
eta=c[0].H*c[1].H-c[2].H*c[3].H
test(H*eta-eta*H-U*eta)
Splus=c[0].H*c[1]+c[2].H*c[3]
test(H*Splus-Splus*H)
vac=I(16)[:,0]
sing=(c[0].H*c[3].H-c[1].H*c[2].H)*vac/r(2)
double=(c[0].H*c[1].H+c[2].H*c[3].H)*vac/r(2)
test(H*sing+2*t*double)
test(H*double-U*double+2*t*sing)
for overlap,factors in [(R(1,2),(1/r(6),1,1/r(3))),(-R(1,3),(1,r(R(3,8)),1/r(8)))]:
    G=(1-overlap)*I(3)+overlap*s.ones(3)
    V=M([[1,1,1],[1,-1,1],[1,0,-2]])*s.diag(*factors)
    test(V.H*G*V-I(3))
C=M([[1,i],[0,1]])/r(3)
test(s.trace((C*C.H)**2)-R(7,9))
for val in [(3+r(5))/6,(3-r(5))/6]:
    test((C*C.H-val*I(2))*M([3*val-1,-i]))
gam=[kron(I(2),Y),kron(I(2),Z),kron(Y,X),kron(Z,X),kron(X,X)]
for j,A in enumerate(gam):
    test(A*A-I(4))
    for B in gam[:j]:test(A*B+B*A)
rho=(I(4)-(gam[1]+gam[3])/r(2))/4
for pm in [-1,1]:
    p=(I(2)+pm*X)/2;pj=kron(p,I(2))
    test(pj*rho*pj-kron(p,I(2)-Z/r(2))/4)
print("Fermionic signs and pair symmetry, Gram normalization, density matrices and projectors OK")
