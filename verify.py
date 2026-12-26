
import csv,subprocess,math
summ=dict(l.strip().split('=') for l in open('summary.txt'))
def taup(n):
 divs=[d for d in range(1,n+1) if n%d==0]
 return len({d.bit_length()-1 for d in divs}),len(divs)
# solver at small N vs direct divisor enumeration
import tempfile,os
with tempfile.TemporaryDirectory() as td:
 out=subprocess.check_output([os.path.abspath('./solver'),'10000'],text=True,cwd=td)
 s2=dict(l.strip().split('=') for l in open(os.path.join(td,'summary.txt')))
sp=sum(taup(n)[0] for n in range(1,10001));st=sum(taup(n)[1] for n in range(1,10001))
assert sp==int(s2['sum']) and st==int(s2['sumtau']),(sp,st,s2)
# restore full summary by rerunning is expensive; instead check checkpoint table internal consistency
rows=list(csv.DictReader(open('table.csv')))
for r in rows:
 assert abs(float(r['mean_tau_plus'])-int(r['sum_tau_plus'])/int(r['x']))<1e-6
# known values tau+(6)=3, tau+(12)=4
assert taup(6)[0]==3 and taup(12)[0]==4
print('verify448 OK: direct divisors N=10000, known tau+(6),tau+(12), checkpoint consistency')

