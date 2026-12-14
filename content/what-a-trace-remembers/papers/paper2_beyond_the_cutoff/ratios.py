import numpy as np
for N in [2048,4096]:
    h = 1.6/N
    x = np.arange(-N,N+1)*h
    y = np.pi*np.exp(2*np.abs(x))
    f = 0.5*np.exp(np.abs(x)/2)*sum(
        k*k*y*(2*k*k*y-3)*np.exp(-k*k*y) for k in range(1,6))
    C = h*np.correlate(f,f,"full")[2*N:]
    u = np.arange(2*N+1)*h
    w = np.full_like(u,2.0)
    w[1::2] = 4.0
    w[[0,-1]] = 1.0
    for gamma in (14.134725141734694,21.022039638771555,25.01085758014569):
        slope = -h*np.sum(x*f*np.sin(gamma*x))
        numerator = h*np.sum(w*C*np.sin(gamma*u))/3
        ratio = numerator/slope**2
        print(N,gamma,ratio,np.log10(ratio))
