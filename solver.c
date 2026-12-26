
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){int N=argc>1?atoi(argv[1]):50000000;
unsigned int*mask=calloc(N+1,4);unsigned short*tau=calloc(N+1,2);
for(int d=1;d<=N;d++){unsigned int bit=1u<<(31-__builtin_clz(d));
 for(int m=d;m<=N;m+=d){mask[m]|=bit;tau[m]++;}}
FILE*h=fopen("hist.csv","w");fprintf(h,"tau_plus,count\n");
long long hist[64]={0};long long sum=0,sumtau=0;int maxtp=0,arg=0;
long long checkpoints[8];int nc=0;for(long long x=10;x<=N;x*=10)checkpoints[nc++]=x;
printf("x,sum_tau_plus,mean_tau_plus,sum_tau,max_tau_plus,argmax\n");
int ci=0;long long ratio_hist[11]={0};
for(int n=1;n<=N;n++){int tp=__builtin_popcount(mask[n]);sum+=tp;sumtau+=tau[n];hist[tp]++;
 if(tp>maxtp){maxtp=tp;arg=n;}
 int bucket=(int)(10.0*tp/tau[n]);if(bucket>10)bucket=10;ratio_hist[bucket]++;
 if(ci<nc&&n==checkpoints[ci]){printf("%d,%lld,%.6f,%lld,%d,%d\n",n,sum,(double)sum/n,sumtau,maxtp,arg);ci++;}}
for(int i=0;i<64;i++)if(hist[i])fprintf(h,"%d,%lld\n",i,hist[i]);
fclose(h);
FILE*s=fopen("summary.txt","w");
fprintf(s,"N=%d\nsum=%lld\nsumtau=%lld\nmaxtp=%d\nargmax=%d\n",N,sum,sumtau,maxtp,arg);
for(int i=0;i<=10;i++)fprintf(s,"ratio_bucket_%d=%lld\n",i,ratio_hist[i]);
fclose(s);return 0;}
