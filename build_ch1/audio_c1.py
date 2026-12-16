import subprocess, sys, numpy as np
sys.path.insert(0,'/home/claude/build_c1')
from cfg_c1 import V, TOTAL, OFF
import ov_c1 as O
SR=44100; OUT='/home/claude/work/outc1'; SF='/home/claude/work/ref/sfx/'
def load(p,af=None):
    cmd=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
N=int(TOTAL*SR); mix=np.zeros((N,2),np.float32)
nar=load(OUT+'/nar.wav','loudnorm=I=-16:TP=-1.5:LRA=11'); o=int(OFF*SR); mix[o:o+len(nar)]+=nar[:N-o]
bus=np.zeros_like(mix); g=10**(-14/20)
def put(n,t,gn=1.0):
    s=load(SF+n+'.wav')*g*gn; i=int(t*SR)
    if i<0 or i>=N: return
    e=min(N,i+len(s)); bus[i:e]+=s[:e-i]
def count(c0,land,n=9,gn=0.6):
    out=[('tick',c0+(land-c0)*(k/n)**0.8,gn) for k in range(n)]; out.append(('impact',land,0.55)); return out
st=lambda a,g=0.9:('stamp',V(a),g)
tk=lambda a,g=0.8:('tick',V(a),g)
ev=[('riser_short',0.55,0.8)]   # chapter-title riser, same timing/level as the earlier chapters
ev+=[st(1.0),st(4.8),st(41.0),st(66.6),st(104.4),st(109.7),st(131.6,0.6),st(132.7,0.7)]
ev+=[tk(a) for a in (3.2,7.2,7.88,20.8,22.98,26.12,28.38,30.82,34.86,48.78,53.42,56.02,62.2,69.64,72.76,78.64,81.8,89.6,94.0,101.2,101.65,115.08,118.22,120.94,125.38,128.2,128.9,134.9,135.9,137.64)]
ev+=[('impact',V(97.6),0.55),('impact',V(134.04),0.4),('whoosh_up',V(9.1),0.7),('whoosh_up',V(34.65),0.7),('whoosh_up',V(137.1),0.5)]
for C in (O.P1,O.P2): ev+=count(C['c0'],C['land'])
ev+=count(V(63.64),V(64.56),n=8)
for r in O.GL[1:]: ev+=count(V(r['g0']),V(r['g1']),n=8,gn=0.45)
for r in O.PC+O.RS: ev+=count(V(r['g0']),V(r['g1']),n=7,gn=0.45)
for n,t,gn in ev: put(n,t,gn)
mix+=bus
dr=load(SF+'drone_bed_30s.wav')*10**(-34/20)
bed=np.tile(dr,(int(TOTAL*SR/len(dr))+1,1))[:N]
env=np.ones(N,np.float32); fi,fo=int(1.5*SR),int(2.0*SR)
env[:fi]=np.linspace(0,1,fi); env[-fo:]=np.linspace(1,0,fo)
mix+=bed*env[:,None]
t0=int((TOTAL-1.1)*SR); mix[t0:]*=np.linspace(1,0,N-t0)[:,None]
mix=np.clip(mix,-0.98,0.98); mix.tofile(f'{OUT}/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',f'{OUT}/mix.f32',f'{OUT}/mix.wav'],check=True)
print('audio done',len(ev))
