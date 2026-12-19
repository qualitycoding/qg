import mpmath as mp
mp.mp.dps=50
mx=0
for k in range(0,401):
    th=mp.pi/(k+2)
    D2=sum((mp.sin((n+1)*th)/mp.sin(th))**2 for n in range(k+1))
    mx=max(mx,abs(D2-(k+2)/(2*mp.sin(th)**2))/D2)
    # geometric-sum step
    w=mp.e**(2j*th); g=sum(w**n for n in range(k+2))
    assert abs(g)<1e-40
print('k=0..400 max rel err D^2 formula', mp.nstr(mx,3))
# mutations: sum to k+2 (adds sin^2(pi)=0: still fine); sum to k (should break); half-angle theta=pi/(k+2) with omega=e^{i pi/(k+2)} (breaks)
k=7; th=mp.pi/(k+2)
print('sum n=0..k sin^2 (nth)', mp.nstr(sum(mp.sin(n*th)**2 for n in range(k+1)),8),' vs (k+2)/2 =',(k+2)/2.0,' (mutation: truncated range fails)')
w=mp.e**(1j*th); print('mutation omega=e^{i theta}: |sum|', mp.nstr(abs(sum(w**n for n in range(k+2))),5))
