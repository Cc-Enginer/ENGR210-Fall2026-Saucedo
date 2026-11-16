def NewtonRaphson(f,fprime, x0, tol = 1e-3, mixiter = 1000):
    xguess = x0
    Converged = False
    for i in range(maxiter):
        xnew = xguess -f(xguess)/fprime(xguess)
        err = abs(xnew-xguess)
        xguess = xnew
        if err < tol:
            Converged = True
            break
    return xguess, Converged

if __name__ =='__main__':
       import math as m
    def my_func(theta):
       
        v, d0, L = 50, 4, 10
        return V - L *(theta - m.sin(theta))*d0**2/8
    def my_func_prime(theta):
        L, d0 = 4, 10
        return -L *d0**2/8*(1-m.cos(theta))
    result = NewtonRaphson(my_func, my_func_prime, m.pi/4)
    print(result)
    