"""SymPy checks for PHY5410_Parity.tex, independent of the typesetting."""
import sympy as s

def check(expr):
    assert s.simplify(expr) == 0, expr

def matrix(expr):
    for element in expr:
        check(element)

# Page 3. The common factor 2 pi C drops out of the ratios.
u, A, b, c = s.symbols("u A b c", real=True)
W = 1 + A*u + b*u**2
F = s.integrate(W, (u, 0, 1))
B = s.integrate(W, (u, -1, 0))
check((F-B)/(F+B) - A/(2*(1+b/3)))
check(s.integrate(u*W.subs(b, 0), (u, -1, 1))/2 - A/3)
front = s.integrate(W.subs(b, 0), (u, c, 1))
back = s.integrate(W.subs(b, 0), (u, -1, -c))
check((front-back)/(front+back) - A*(1+c)/2)
e1, e2, t1, t2 = s.symbols("e1 e2 t1 t2", positive=True)
ratio_sq = (e1*t1*F)*(e2*t2*F)/((e2*t1*B)*(e1*t2*B))
check(ratio_sq - (F/B)**2)
check(2*(F-B).subs(b,0)/(F+B).subs(b,0) - A)
print("1. Half spheres, cones, first moment and efficiency cancellation OK")

# Pages 5-6. The orbital contribution is computed as a differential operator
# in momentum space. In these calculations hbar = 1.
i, I = s.I, s.eye(2)
X, Y, Z = s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-i],[i,0]]), s.diag(1,-1)
sig = [X, Y, Z]
p = s.symbols("px py pz", real=True)
K = sum((pk*sk for pk,sk in zip(p,sig)), s.zeros(2))
matrix(K*K - sum(pk**2 for pk in p)*I)
for a in range(3):
    j, k = (a+1)%3, (a+2)%3
    cross = sig[j]*p[k] - sig[k]*p[j]
    KL = i*(p[j]*K.diff(p[k]) - p[k]*K.diff(p[j]))
    KS = (K*sig[a] - sig[a]*K)/2
    matrix(KL + i*cross)
    matrix(KS - i*cross)
    matrix(KL + KS)
# z = exp(i phi), w = tan(theta/2). Conjugating z sends it to 1/z.
w = s.symbols("w", real=True)
z = s.symbols("z", nonzero=True)
cost, sint = (1-w**2)/(1+w**2), 2*w/(1+w**2)
h = s.Matrix([[cost, sint/z],[sint*z, -cost]])
U = s.Matrix([[1,-w/z],[w*z,1]])/s.sqrt(1+w**2)
matrix(h*U - U*Z)
matrix(U.H.subs(s.conjugate(z),1/z)*U - I)
print("2. Three commutators, normalized spinors and spectrum OK")

# Pages 8-9. v = r exp(i phi). Expand the exact lower branch in lambda.
d, r = s.symbols("Delta r", positive=True)
l = s.symbols("lambda", real=True)
D = s.sqrt(d**2 + 4*l*l*r*r)
V = s.Matrix([[0,r*z],[r/z,0]])
H = s.diag(0,d) + l*V
E = (d-D)/2
t = -2*l*r/(z*(d+D))
matrix((H-E*I)*s.Matrix([1,t]))
check(E.series(l,0,4).removeO() + l**2*r**2/d)
weight = t*t.subs(z,1/z)
q = (1-d/D)/2
check(weight/(1+weight) - q)
check(q.series(l,0,4).removeO() - l**2*r**2/d**2)
for sign in (-1,1):
    matrix((V-sign*r*I)*s.Matrix([1,sign/z]))
print("3. Complex off-diagonal phase, odd weight and degenerate branches OK")

# Page 10. Omit the common factor 1/sqrt(4 pi) in both partial waves.
even = s.Matrix([1,0])
odd = s.Matrix([-cost,-z*sint])
matrix(h*even + odd)
matrix(h*odd + even)
g = s.symbols("g", real=True)
D = s.sqrt(d**2 + 4*l**2*g**2)
t = 2*l*g/(d+D)
psi = even + t*odd
density = (psi.T.subs(z,1/z)*psi)[0]/(1+t**2)
check(density - (1-2*l*g*cost/D))
print("4. Partial wave mixing and angular interference sign OK")
