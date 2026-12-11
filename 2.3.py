import scipy.optimize as opt
from scipy.integrate import quad
def objective(x):return x[0]**2+x[1]**2
result=opt.minimize(objective,[1,1])
print(f"Optimalsolution:{result.x}")
def integrand(x):
    return x**2
area,error=quad(integrand,0,2)
print(f"Integralresult:{area:.2f}")
