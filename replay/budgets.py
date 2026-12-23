"""Independent read-only, standard-library check of the historical example, with continuous d.
No automatic downloads or changes to the archive. Python >=3.9. Writes CSV to stdout."""
import math as m
import csv,sys
# 2026-12-01 code, lines 90-99 and historical log, lines 102-109
scenarios = [
 ('月极永久阴影区·无源',.01,18.1,3.301e19,44.3),
 ('月极永久阴影区·升温1K',112.6,20.,2.076e23,52.1),
 ('南极东部',32040.,263.,3.885e24,54.7),
 ('月面熔岩管',360.,250.,5.677e22,50.9),
 ('地球深海',1e8,275.,8.177e27,61.4),
 ('木卫二',1e10,273.,6.848e29,65.3),
 ('土卫二',1e5,273.,1.111e25,55.6),
 ('L4/L5 与月球远距逆行轨道',100.,30.,1.261e23,51.6)]
p=.001
eta=.2
cost=10
entropy=-p*m.log2(p)-(1-p)*m.log2(1-p)
def solve(P,T,energy,risk):
    q=1.380649e-23*T*m.log(2)
    E=min(1000*299792458.**2,P*31557600)
    def C(d):
        V=63*d**3
        e=q*((1+V*entropy)/eta+V*cost) if energy else q/eta*V*(1+cost)
        return E/e
    def gap(d):
        pl=.1*(p/.01)**((d+1)/2)
        return C(d)*pl*31.5*d-.1 if risk else C(d)*pl-.01
    lo,hi=5.,151.
    assert gap(lo)>0>gap(hi)
    for _ in range(100):
        mid=(lo+hi)/2
        if gap(mid)>0: lo=mid
        else: hi=mid
    assert abs(gap(hi))<1e-13
    return C(hi),hi
def echo(x):
    return (x-1+m.exp(-x))/(x-3+4*m.exp(-x/2)-m.exp(-x))
def check():
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['情景','W','K','旧网页C','旧网页d','仅换能耗C','仅换风险C','脚本C','脚本d','脚本与旧网页C之比','历史日志C','日志d','脚本2log2C'])
    for n,P,T,logC,logd in scenarios:
        c0,d0=solve(P,T,False,False)
        c1,d1=solve(P,T,True,True)
        assert float('%.3e'%c1)==logC and float('%.1f'%d1)==logd
        out.writerow([n,P,T,'%.9e'%c0,'%.5f'%d0,'%.9e'%solve(P,T,True,False)[0],
                      '%.9e'%solve(P,T,False,True)[0],'%.9e'%c1,'%.5f'%d1,'%.6f'%(c1/c0),
                      '%.3e'%logC,logd,'%.3f'%(2*m.log2(c1))])
    # Direct quadrature of the normalized, one-sided Gaussian PSD for sigma=1
    # using 60000 midpoint bins in 0<f<12 f_UV. The OU tail has no finite second moment.
    fuv=1.5
    df=12*fuv/60000
    f=[(i+.5)*df for i in range(60000)]
    mass=[m.sqrt(2/m.pi)/fuv*m.exp(-.5*(x/fuv)**2)*df for x in f]
    g=m.fsum((2*m.pi*x)**2*w for x,w in zip(f,mass))
    assert abs(m.fsum(mass)-1)<1e-13 and abs(g-(2*m.pi*fuv)**2)<1e-10
    H=67.4e3/3.0857e22
    factor=(2*m.pi*fuv*1.52e-17)**2/(6*H**2)
    print('Gaussian second moment',g,'sigma divisor',m.sqrt(g),'16pi ratio', factor,'32pi ratio',factor/2,file=sys.stderr)
    print('OU echo exponent ratios for 0.1 and 0.05',echo(.1),echo(.05),'toy scale (GeV)',2000/(8*m.pi)**.25,file=sys.stderr)
if __name__=='__main__':
    check()
