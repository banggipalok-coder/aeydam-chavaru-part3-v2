# susun-kata.py — menyelaraskan naskah.txt ke jeda di suara.wav (tanpa pengenal suara). Keluaran work/words.json
import numpy as np, subprocess, json, re
raw=subprocess.run(['ffmpeg','-v','error','-i','suara.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16)/32768.; h=160; n=len(x)//h; DUR=len(x)/16000
e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
on=e>-41
S=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j]: j+=1
        S.append([i,j]); i=j
    else: i+=1
M=[S[0]]
for a in S[1:]:
    if a[0]-M[-1][1]<13: M[-1][1]=a[1]
    else: M.append(a)
M=[[a/100,b/100] for a,b in M if b-a>=7]
W=[]; 
for p in open('naskah.txt').read().split('\n'):
    ws=p.split()
    for k,w in enumerate(ws): W.append(dict(w=w,par=k==len(ws)-1))
def suku(w):
    w=re.sub(r'[^a-z]','',w.lower()); v=re.sub(r'(ai|au|oi)(?=$)','a',w); return max(1,len(re.findall('[aiueo]',v)))+.12*len(w)
for w in W: w['s']=suku(w['w']); w['t']=0 if not re.search(r'[.,!?]$',w['w']) else (1 if w['w'][-1]==',' else 2)
N=len(W); K=len(M); cs=np.concatenate([[0],np.cumsum([w['s'] for w in W])]); tot=sum(b-a for a,b in M); rate=tot/cs[-1]
INF=1e9; C=np.full((K+1,N+1),INF); B=np.zeros((K+1,N+1),int); C[0,0]=0
for k in range(K):
    a,b=M[k]; d=b-a; gap=(M[k+1][0]-b) if k+1<K else 2
    for i in range(k,N):
        if C[k,i]>=INF: continue
        for j in range(i+1,min(N,i+26)+1):
            q=(cs[j]-cs[i])*rate; c=((d-q)/(.10+.16*np.sqrt(max(q,.1))))**2*.5
            t=W[j-1]['t']
            c+= {0:3+6*min(gap,1),1:(abs(gap-.38)*2.0),2:max(0,.5-gap)*5}[t]
            if W[j-1]['par']: c+=max(0,.7-gap)*4
            c+=sum({0:0,1:1.0,2:4.5}[W[m]['t']] for m in range(i,j-1))
            if C[k,i]+c<C[k+1,j]: C[k+1,j]=C[k,i]+c; B[k+1,j]=i
j=N; out=[]
for k in range(K,0,-1):
    i=B[k,j]; out.append((k-1,i,j)); j=i
out.reverse(); R=[]
for k,i,j in out:
    a,b=M[k]; q=cs[j]-cs[i]
    for m in range(i,j): R.append(dict(w=W[m]['w'],s=round(a+(cs[m]-cs[i])/q*(b-a),3),e=round(a+(cs[m+1]-cs[i])/q*(b-a),3)))
    g=(M[k+1][0]-b) if k+1<K else DUR-b
    print(f"{a:7.2f}-{b:7.2f} gap {g:4.2f} x{(b-a)/(q*rate):4.2f}  "+' '.join(W[m]['w'] for m in range(i,j)))
# batas kalimat yang dipastikan dari jeda (awal segmen, akhir segmen, kata pertama, jumlah kata)
def paksa(a,b,i,n):
    q=sum(W[m]['s'] for m in range(i,i+n)); c=0
    for m in range(i,i+n): R[m]['s']=round(a+c/q*(b-a),3); c+=W[m]['s']; R[m]['e']=round(a+c/q*(b-a),3)
def cari(fr):
    F=fr.split(); L=[w['w'] for w in W]
    for i in range(N):
        if L[i:i+len(F)]==F: return i,len(F)
    raise SystemExit('tidak ada: '+fr)
for a_,b_,fr in [(7.38,8.19,'"Bel sekolah?"'),(9.01,9.94,'Rahman menatap Mada.'),(19.92,20.53,'"Tas saya, Pak."'),(21.61,22.64,'Rahman diam lama.'),(25.11,26.07,'Kamu katanya pindah."'),(27.17,27.86,'"Di kertas, Pak."'),(28.82,30.51,'Nando mengambil bel kecil dari tasnya.'),(59.20,61.62,'Malu kalau warga tahu anaknya putus sekolah karena utang."'),(62.67,63.95,'Rahman menghela napas.'),(74.68,75.69,'membuatmu hilang."'),(76.76,79.17,'Lampu dermaga yang mati tiga malam tiba-tiba menyala.'),(98.40,101.83,'"Loker tujuh belas untuk siapa saja yang masih mau belajar."'),(102.68,103.50,'Minggu berikutnya,'),(103.70,105.67,'loker tujuh belas dibuka untuk semua murid.')]: paksa(a_,b_,*cari(fr))
assert all(R[i]['e']<=R[i+1]['s']+1e-3 for i in range(N-1))
json.dump(R,open('work/words.json','w'),ensure_ascii=False); print(N,K,DUR,C[K,N])
