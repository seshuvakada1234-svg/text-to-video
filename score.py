"""Original chapter score, accent timing and narration ducking."""
import math
import numpy as np
import soundfile as sf
S=44100;F=1470
def mix(ch,rows,pipe,takes):
 start=rows[0][4];N=(rows[-1][-1]-start)*F
 rng=np.random.default_rng(ch*13)
 voice=np.zeros(N,'f');score=np.zeros((N,2),'f')
 def note(sec,seconds,freq,level,pan=.5,style=0):
  k=int(S*sec);n=min(N-k,int(S*seconds))
  if n<1 or k<0:return
  x=np.arange(n,dtype=np.float32)/S
  z=x/seconds
  if style==3:
   y=rng.normal(size=n).astype('f')
   y=np.convolve(y,np.ones(17,'f')/17,'same')*np.exp(-((z-.63)/.18)**2)
  elif style==4:
   y=np.sin(6.28318*(freq*x+4*(1-np.exp(-x*25))))*np.exp(-z*6)
  else:
   env=(1-np.exp(-x*[2.3,90,230][style]))*np.exp(-z*[2.8,5,6][style])
   phase=6.2831853*x*freq+.035*np.sin(17*x)
   y=(np.sin(phase)+.248*np.sin(phase*2.002)+.07*np.sin(phase*3.99))*env
  y*=level*np.minimum(1,(seconds-x)*7)
  score[k:k+n,0]+=y*(1-pan);score[k:k+n,1]+=y*pan
 for i,j,c,l,a,b,z,k in rows:
  x,s=sf.read(takes / ('%d_%d.flac'%(i,j)),dtype='float32')
  assert s==S
  b=(b-start)*F
  x*=.14/max(.019,np.sqrt(np.mean(x*x)))
  n=min(len(x),N-b);voice[b:b+n]=x[:n]
  if j==0 and i in [5,6,13,24,26,31,44,53,54,64,71,77,93,98,107,128,130]:
   at=(a-start)/30
   note(at,.95,50,.08,.5,4);note(max(0,at-.4),.7,0,.059,.5,3)
   if i in [6,53,128]:note(at+.12,.36,988,.046,.55,2);note(at+.23,.56,1320,.036,.45,2)
 bpm=[0,96,104,78,90,104,100,86,104,108,88,76][ch];beat=60/bpm;root=[0,38,41,45,36,38,41,38,36,40,41,38][ch]
 prog=[[0,7,14,15],[-4,3,12,15],[-2,5,10,14],[-5,2,10,14]]
 if ch in [3,7,10,11]:prog=prog[::-1]
 def hz(v):return 440*2**((v+root-69)/12)
 for bar in range(math.ceil(N/S/beat/4)):
  sec=bar*4*beat;chord=prog[(bar+ch)%4]
  for j,key in enumerate(chord):
   note(sec+j*.08,beat*7,hz(key+12),.021,.17+.21*j)
  note(sec,beat*3.9,hz(chord[0]),.064,.5,1)
  if bar%8!=7:
   for m in range(4):
    sec1=sec+beat*m
    if ch not in [3,11] and m%2==0:note(sec1,.42,54,.05,.5,4)
    if m in (0,3) or ch in (5,6,8,9):
     note(sec1+beat*.5,beat*1.8,hz(chord[(m+bar)%4]+24),.019,.72 if m%2 else .28,1)
   if bar%4==3:note(sec+beat*2.9,beat*1.4,0,.034,.65,3)
 if ch==11:
  for k in [0,7,15,24]:note(N/S-3.5,3.5,hz(k),.05,.5)
 mask=np.sqrt((voice.reshape(-1,F)**2).mean(1))
 duck=1-.48*np.minimum(1,np.convolve(np.pad(mask>.02,(8,8)),np.ones(17)/8,'valid'))
 amp=np.minimum(1,np.arange(len(mask))/11)*np.minimum(1,np.arange(len(mask))[::-1]/32)*duck
 score*=np.repeat(amp,F)[:,None];score+=voice[:,None]
 pipe.stdin.write(score.tobytes());print('mixed',ch,N/S,flush=True)
