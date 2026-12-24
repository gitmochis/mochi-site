import numpy as np,subprocess
sr=44100;x=np.fromfile('s.raw',dtype='<f4').reshape(-1,2);m=x.mean(1);print('dur',len(m)/sr)
h=1024;N=4096;w=np.hanning(N);fr=np.lib.stride_tricks.sliding_window_view(m,N)[::h]*w
P=np.abs(np.fft.rfft(fr,axis=1));f=np.fft.rfftfreq(N,1/sr);b=np.clip(np.digitize(f,np.geomspace(60,6000,81)),0,81)
B=np.stack([P[:,b==k].sum(1) for k in range(1,81)],1);B=np.log1p(B);B-=B.mean(0);B/=B.std(0)+1e-6
fl=np.maximum(0,np.diff(np.log1p(P),axis=0)).sum(1);fl-=fl.mean();F=sr/h
ac=[(fl[:-l]*fl[l:]).mean() for l in range(1,int(10*F))];pk=sorted(range(20,len(ac)),key=lambda i:-ac[i])[:8];print('periodo s',[round((i+1)/F,2) for i in pk])
xf=6.0;n=int(xf*F);best=[]
for L in range(int(66*F),int(79*F)):
    a=B[:n];c=B[L:L+n];s=(a*c).sum()/np.sqrt((a*a).sum()*(c*c).sum());g=np.corrcoef(fl[:n],fl[L:L+n])[0,1];best.append((s+.5*g,s,g,L/F))
best.sort(reverse=True);print([tuple(round(v,2) for v in q) for q in best[:6]])
L=int(best[0][3]*sr)
# ajuste fino por correlação da forma de onda
n=int(xf*sr);r=np.arange(-1500,1500,4);L+=int(max(r,key=lambda d:float(m[:n:3]@m[L+d:L+d+n:3])))
t=np.linspace(0,1,n)[:,None];c=np.corrcoef(m[:n],m[L:L+n])[0,1];print('L',L/sr,'corr',c)
o=x[:L].copy();o[:n]=x[:n]*np.sin(t*np.pi/2)+x[L:L+n]*np.cos(t*np.pi/2)
pad=int(.5*sr);out=np.concatenate([o[-pad:],o,o[:pad]]);out/=max(1,np.abs(out).max()/.95)
out.astype('<f4').tofile('l.raw');print('loopStart .25 loopEnd',.25+L/sr)
subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 2 -i l.raw -b:a 112k trilha-satori.mp3',shell=True,check=True)
k=int(.5*sr);j=np.concatenate([o[-10*k:],o[:16*k]]);print('dB por .5s na emenda',[round(20*np.log10(np.sqrt((j[i:i+k]**2).mean()))) for i in range(0,len(j)-k+1,k)])
