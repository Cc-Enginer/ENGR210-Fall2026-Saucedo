import math as m
def Bisection(f, bracket, abs_tol):
    xL, xU = bracket
    iters = m.ceil(m.log((xU - xL)/abs_tol)/m.log(2) - 1)
    fxL = f(xL)
    fxu = f(xU)
    for i in range(iters):
        xR = (xL + xU)/2
        fxR= f(xR)
        if fxR == 0:
            break
        elif fxR*fxL < 0:
            xU = xR
            fxU = fxR
        else:
            xL = xR
            fxL = fxR
        print(xL, xU)
    return(xL + xU)/2


if __name__ == '__main__':
    def my_func(mass):
        v, c, g, t = 35, 15, 9.8, 9
        return v - g*mass/c*(1-m.exp(-c/mass*t))
    
        print(my_func(32), my_func(64
                              ))
    
    result = Bisection(my_func, (32,64), 0.001)
    print(result, 'mass in kg')