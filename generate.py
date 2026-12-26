
import csv,json
rows=list(csv.DictReader(open('table.csv')))
summ=dict(l.strip().split('=') for l in open('summary.txt'))
hist={int(r['tau_plus']):int(r['count']) for r in csv.DictReader(open('hist.csv'))}
res=dict(N=int(summ['N']),sum_tau_plus=int(summ['sum']),mean=int(summ['sum'])/int(summ['N']),
 sum_tau=int(summ['sumtau']),max_tau_plus=int(summ['maxtp']),argmax=int(summ['argmax']),
 checkpoints=rows,hist=hist,
 ratio_buckets={i:int(summ[f'ratio_bucket_{i}']) for i in range(11)})
json.dump(res,open('results.json','w'),indent=1);print({k:res[k] for k in res if k!='hist'})
