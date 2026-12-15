"""Original instrument bank and stereo mixer for LOOSE THREAD. 48 kHz, no samples."""
import os,sys
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
import localdeps
import numpy as np
from scipy import signal as ss
from scipy import ndimage as nd
from scipy.io import wavfile
from functools import lru_cache
from math import pi
from time import perf_counter
F=48000
N=F*90
rng=np.random.default_rng(33)
tau=2*pi
sin=np.sin
exp=np.exp
def sec(s):
    return np.arange(round(s*F),dtype='f8')/F
def ramp(t,a,b):
    u=np.clip((t-a)/(b-a),0,1)
    return u*u*(3-2*u)
def filt(s,f,mode='low',order=2):
    return ss.sosfilt(ss.butter(order,f,mode,fs=F,output='sos'),s,axis=0)
def freq(n):return 440*2**((n-69)/12)
def wave(n):return rng.normal(0,1,n)
def norm(s):
    return s/max(np.max(np.abs(s)),1e-8)
def rms(s):
    return np.sqrt(np.mean(s**2))
def air(t,band):
    y=filt(wave(len(t)),band,'band')
    return y/max(rms(y),1.e-6)
def drift(t,rate):
    num=max(int(t[-1]*rate)+1,4)
    return np.interp(t,np.linspace(0,t[-1],num),wave(num))
@lru_cache(600)
def synth(voice,n,dur):
    f=freq(n)
    if voice in ('felt','bell','lute','glass','reed','key','marimba'):
        decay=dict(felt=2.1,bell=3,lute=1.6,glass=2.4,reed=.31,key=1.13,marimba=.52)[voice]
        t=sec(dur+min(1.9,decay))
        x=tau*f*t
        if voice=='felt':
            y=0.
            # paired strings with inharmonic upper partials
            for i,a in enumerate([1,.45,.31,.091,.117,.045,.026,.023,.011,.015,.008],1):
                if i*f>15100:break
                z=x*i*(1+.000041*i*i)
                y+=a*(sin(z+.16*i)+.46*sin(z*1.00139+.26*i))*exp(-t*(1.19+.47*i)*(.59+.55*n/73))
            y+=.052*air(t,[134,1900])*exp(-t*64)
            y*=1.-exp(-t*221)
        if voice=='bell':
            y=(sin(x+.26*sin(2.005*x)*exp(-t*5))+.25*sin(x*2.009)*exp(-t*1.6)+.154*sin(x*2.995)*exp(-t*3.8)+.12*sin(x*4.16)*exp(-t*6)+.04*sin(x*6.16)*exp(-t*8))
            y*=exp(-1.61*t)*(1.-exp(-t*690))
        if voice=='lute':
            x+=.217*sin(t*33.)+.83*(1-exp(-t*98))
            y=sum(sin(x*i+.27*i)*np.sin(i* .461)**2*exp(-t*(3.91+.68*i))/i**.92 for i in range(1,17) if i*f<14500)
            y+=.132*sin(x)*exp(-t*2.44)
            y+=.036*air(t,[900,6800])*exp(-t*112)
            y*=1.-exp(-610*t)
        if voice=='glass':
            y=sin(x+1.22*sin(x*1.999)*exp(-4.*t))+.13*sin(x*4.03)*exp(-4*t)
            y*=(1.-exp(-t*14))*exp(-t*1.87)
        if voice=='reed':
            x+=.29*sin(31.1*t)*ramp(t,.0,.29)+2.25*exp(-t*31)+.043*drift(t,33)
            y=sin(x)+.13*sin(2*x+.4)+.068*sin(3*x)+.016*sin(5*x)+.026*air(t,[970,5400])
            y*=(1.-exp(-16*t))*(.91+.067*drift(t,9.5))*exp(-t*.38)
        if voice=='key':
            y=sin(x+1.27*exp(-6*t)*sin(x*2))+.21*sin(2.001*x)*exp(-5*t)
            y*=exp(-t*2.18)*(1.-exp(-t*380))
        if voice=='marimba':
            y=(sin(x)+.69*sin(3.97*x)*exp(-t*52)+.23*sin(9.1*x)*exp(-t*77))*exp(-t*9.6)*(1.-exp(-t*680))
        y*=exp(-np.maximum(t-dur,0)*(8 if voice!='reed' else 18))
    elif voice in ('bass','pulse','sub','chip','tri','dawn','bright','pluck','lead','juno'):
        t=sec(dur+.26)
        x=tau*f*t
        if voice in ('bass','pulse','sub'):
            x=x-1.27*exp(-t*83.)
            if voice=='bass':
                y=sin(x+.49*exp(-t*10)*sin(2*x))+.46*sin(x*2)*exp(-t*4)+.13*sin(x*3)
                y=np.tanh(1.23*y)
            elif voice=='sub':y=sin(x)+.21*sin(2*x)
            else:y=sin(x)+.31*sin(2*x)+.28*sin(3*x)*exp(-t*4)+.21*sin(4*x)*exp(-t*6)
            y*= (.71+.29*exp(-t*11))*exp(-t*.26)
        if voice=='chip':
            y=sum(sin(i*x)/i for i in range(1,24,2) if i*f<14900)+.16*sin(2*x)
            y*=.67+.33*exp(-25*t)
        if voice=='tri':
            y=2/pi*np.arcsin(sin(x))
        if voice in ('dawn','bright','lead','juno'):
            y=0.
            if voice=='lead':x+=.175*sin(33.1*t)*ramp(t,.11,.29)+1.48*exp(-t*76.)
            for i in range(1,12):
                if i*f>14400:break
                z=x*i
                w=i**(-1.4 if voice=='dawn' else -1.03)
                if voice=='lead' and i%2==0:w*=.38
                if voice=='juno':w*=exp(-t*i*1.52)
                y+=(sin(z)+.59*sin(z*.99641+.12*i)+.56*sin(z*1.00471+.23*i)+.37*sin(z*1.00841+.36*i))*w
            if voice=='lead':y+=.91*sin(x)+.34*sin(x/2)
            y*=exp(-.56*t)*(.86+.14*exp(-t*9))
        if voice=='pluck':
            y=(sin(x+.6*sin(2.*x)*exp(-t*24))+.37*sin(2.003*x)+.134*sin(x*3.))*exp(-6.6*t)
        y*=(1-exp(-t*(112 if voice in ('lead','dawn') else 518)))*exp(-np.maximum(t-dur,0)*(26 if voice!='chip' else 78))
    elif voice in ('strings','bow','halo','organ','choir'):
        t=sec(dur+.91)
        y=0.
        for j in range(5 if voice!='organ' else 2):
            x=tau*f*t*(1.+.00189*(j-2)*(.37 if voice=='organ' else 1))
            x+=rng.uniform(0,tau)
            x+=.133*sin(rng.uniform(24,36)*t+j)+.104*drift(t,7.42)
            if voice in ('strings','bow'):
                y+=sum(sin(i*x+i*.336)*np.exp(-i*.131)/i**.88 for i in range(1,17) if i*f<11400)
            elif voice=='halo':
                y+=sin(x)+.38*sin(x*1.998)+.19*sin(x*3.01)+.039*sin(x*6.)
            elif voice=='choir':
                for i in range(1,14):
                    y+=sin(i*x)*(.59*exp(-((i*f-617)/172)**2)+.25*exp(-((i*f-1135)/220)**2)+.066*exp(-((i*f-2330)/270)**2)+.21/i)
            else:
                y+=.88*sin(x)+.29*sin(x*2)+.18*sin(x*3)+.29*sin(x*4)+.129*sin(x*6)
        y+=.036*air(t,[147,4600])
        attack={'strings':.37,'bow':.048,'halo':.48,'organ':.086,'choir':.37}[voice]
        y*=ramp(t,0.,min(attack,dur*.61))*exp(-np.maximum(t-dur,0)*(15 if voice=='bow' else 5.71))*(1.+.093*sin(t*3.81+.42*n))
    else:raise ValueError(voice)
    return (norm(y)*ramp(t,t[-1],t[-1]-.026)).astype('f4')

@lru_cache(32)
def hit(voice,k=0):
    f=1.+k*.07
    t=sec(2.2)
    if voice=='kick':
        x=tau*f*(48*t+2.19*(1.-exp(-41*t))+.38*(1.-exp(-291*t)))
        y=np.tanh(1.84*sin(x)*exp(-t*9.2))+.27*air(t,[2600,6100])*exp(-t*350)
        y*=ramp(t,.0,.00068)*ramp(t,.405,.24)
    elif voice in ('snare','rim','clap'):
        y=0.
        for j in range(4):
            z=np.maximum(t-j*.009,0)
            y+=air(t,[920+j*180,8500])*exp(-z*(27 if j==3 else 142))*ramp(z,.0,.0014)
        y+=.68*air(t,[830,2750])*exp(-t*15.)
        if voice=='snare':
            y+=2.47*sin(tau*f*(177*t+.76*(1-exp(-t*105))))*exp(-24.*t)+.83*sin(312*tau*t)*exp(-21*t)
        if voice=='rim':
            y*=exp(-t*53)
            y+=2.61*sin(tau*t*655*f)*exp(-t*106)+2.*sin(tau*t*1513*f)*exp(-t*81)
    elif voice in ('shut','open','crash','shake'):
        decay=dict(shut=61,open=15,crash=2.46,shake=35)[voice]
        y=air(t,[6810,15400])+.21*air(t,[3661,12838])
        y+=sum(.17*np.sign(sin(tau*t*f*i)) for i in [3034,5421,6132,7139,8553,10027])
        y*=exp(-decay*t)*ramp(t,0,.009 if voice=='shake' else .0007)
    elif voice=='tom':
        y=0.
        for i,a in [(74,1.),(118,.55),(170,.45),(253,.29),(436,.086),(682,.078)]:
            y+=a*sin(tau*f*i*(t+.008*(1.-exp(-t*47))))*exp(-t*(5.+i/61))
        y+=.53*air(t,[133,3001])*exp(-45*t)+.171*air(t,[78,302])*exp(-5.*t)
    elif voice=='boom':
        y=air(t,[42,142])*exp(-t*3.4)+1.29*sin(tau*(32*t+3.4*(1.-exp(-24*t))))*exp(-t*3.68)+.44*air(t,[172,2828])*exp(-t*9.3)
    else:raise ValueError(voice)
    end=int(F*dict(kick=.43,shut=.14,open=.54,rim=.17,clap=.58,snare=.7,shake=.32,tom=1.3).get(voice,2.19))
    return norm(y[:end]*ramp(t[:end],0,.00055)*ramp(t[:end],t[end],t[end]-.022)).astype('f4')
class Desk:
    def __init__(self):
        for key in ('music','drums','fx','sub','space','echo'):
            setattr(self,key,np.zeros((N,2),dtype='f4'))
        self.duck=np.ones(N,'f4')
    def write(self,at,sound,level,pan=0,wet=.21,echo=0,bus='music'):
        j=round(at*F)
        start=max(0,-j);stop=min(len(sound),N-j)
        if stop<=start:return
        s=sound[start:stop]
        angle=(pan+1)*pi/4
        for i,k in enumerate([np.cos(angle),np.sin(angle)]):
            y=s*np.float32(level*k)
            sl=slice(j+start,j+stop)
            getattr(self,bus)[sl,i]+=y
            if wet:self.space[sl,i]+=y*wet
            if echo:self.echo[sl,i]+=y*echo
    def note(self,at,voice,n,dur,level,pan=0,wet=.24,echo=0,bus='music'):
        self.write(at,synth(voice,n,dur),level,pan,wet,echo,bus)
    def beat(self,at,voice,level,pan=0,wet=.1,k=0):
        self.write(at,hit(voice,k),level,pan,wet,0,'drums')
        if voice=='kick' and at>=0:
            j=round(at*F);n=min(int(.32*F),N-j)
            t=sec(n/F)
            self.duck[j:j+n]=np.minimum(self.duck[j:j+n],1.-.54*min(1,level*1.47)*exp(-9.7*t)*ramp(t,0,.002))
    def finish(self,save='work/music.wav'):
        print('mixing',flush=True)
        for j in range(1,5):
            n=round((.375*j)*F)
            self.music[n:]+=self.echo[:-n,::(-1 if j%2 else 1)]*(.39**(j-1))
        self.space+=.084*self.music
        # independent decorrelated late tails
        t=sec(3.46)
        for i in range(2):
            h=wave(len(t))*exp(-2.22*t)*ramp(t,.023,.098)
            for sec0 in [.029,.043,.068,.079,.113,.174]:
                h[round((sec0+rng.uniform(0,.013))*F)]+=rng.uniform(9,19)
            h=filt(h,9480)
            h=filt(h,162,'high')
            h=(h/(np.linalg.norm(h)+1e-6)).astype('f4')
            buffer=self.space[:,i]*.91+self.space[:,1-i]*.28
            self.music[:,i]+=ss.oaconvolve(buffer,h)[:N]*.87
        self.music*=self.duck[:,None]
        self.sub*=self.duck[:,None]**1.8
        mix=self.drums+self.music+self.sub+self.fx
        mix=filt(filt(mix,29,'high'),18460)
        vol=nd.uniform_filter1d(np.mean(mix*mix,axis=1),int(.68*F))
        gain=np.clip((.162/np.maximum(.006,vol)**.5)**.72,.41,1.53)
        mix*=gain[:,None]
        mix*=1.09
        peak=nd.maximum_filter1d(np.max(np.abs(mix),axis=1),int(.014*F))
        mix*=nd.uniform_filter1d(np.minimum(1.,1.08/np.maximum(.03,peak)),int(.009*F))[:,None]
        mix=.912*np.tanh(mix*1.134)
        # Ride the level across movements. Keep the quiet air before the reprise.
        knots=[(0,-3.1),(2.6,-2.7),(4,-.4),(6.8,-1.6),(9,-.87),(12,-.3),
               (13.8,.24),(14.51,-2.48),(16,-3.41),(19,-2.11),(22,-1.47),
               (24,.72),(28,.19),(32,.24),(36,.0),(39.53,-.65),(40,.76),
               (44,.74),(49,.87),(51.78,.62),(52.43,-2.91),(53.6,-4.19),(55.64,-2.34),
               (56,.0),(59.5,-.89),(60,-1.67),(63,-1.09),(65,-.44),(68,.91),
               (72,.64),(76,1.02),(80,.83),(81.86,.11),(82.02,1.31),(85.72,1.06),
               (86.18,-1.67),(87.75,-2.51),(90,-3.26)]
        at,db=zip(*knots)
        mix*=10**(np.interp(np.arange(N)/F,at,db)[:,None]/20)
        fade=sec(.026)
        mix[:len(fade)]*=ramp(fade,0,.024)[:,None]
        fade=sec(.59)
        mix[-len(fade):]*=ramp(fade,.589,.013)[:,None]
        print('peak',np.max(np.abs(mix)),'rms',rms(mix),flush=True)
        for j in range(0,90,2):
            print(j,round(20*np.log10(rms(mix[j*F:(j+2)*F])),2))
        wavfile.write(save,F,np.int16(np.clip(mix,-1,1)*32766))
