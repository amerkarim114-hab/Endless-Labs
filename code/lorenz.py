# Lorenz attractor, RK4. Author: Amer Karim
def f(s,r,b,p):x,y,z=p;return (s*(y-x),x*(r-z)-y,x*y-b*z)
def rk4(p,d=.005,s=10,r=28,b=8/3):
    k1=f(s,r,b,p);k2=f(s,r,b,[a+d/2*k for a,k in zip(p,k1)])
    k3=f(s,r,b,[a+d/2*k for a,k in zip(p,k2)]);k4=f(s,r,b,[a+d*k for a,k in zip(p,k3)])
    return [a+d/6*(w+2*x+2*y+z) for a,w,x,y,z in zip(p,k1,k2,k3,k4)]
p=[1,1,1]
for i in range(20000):p=rk4(p)
print("x,y,z after 100 time units: %.3f %.3f %.3f"%tuple(p))
