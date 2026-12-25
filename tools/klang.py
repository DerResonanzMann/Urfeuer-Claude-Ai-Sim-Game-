#!/usr/bin/env python3
"""Klänge fürs Spiel aus freien Aufnahmen (CC0, CC BY, gemeinfrei). klang.py [ausgabe]
Schleifen aus Blanket, Einzelklänge aus den CC0-Aufnahmen in ESC-50. Der Nachweis steht in KLAENGE.md"""
import glob,json,os,subprocess,sys,re
import numpy as np
from scipy.signal import butter,sosfiltfilt
Q='/home/claude/klang/';Z=sys.argv[1] if len(sys.argv)>1 else '/home/claude/dorf/game/k/';os.makedirs(Z,exist_ok=True);R=44100
def lade(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(np.float64)
def hp(x,f):return sosfiltfilt(butter(2,f,'high',fs=R,output='sos'),x)
def tp(x,f):return sosfiltfilt(butter(2,f,'low',fs=R,output='sos'),x)
def rms(x,n):m=len(x)//n;return np.sqrt((x[:m*n].reshape(m,n)**2).mean(1))+1e-7
def mp3(x,n,k='64k'):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a',k,Z+n+'.mp3'],input=np.clip(x,-1,1).astype('<f4').tobytes(),check=True)
def klick(x):o=np.zeros(int(.3*R));o[int(.1*R):int(.1*R)+40]=.9*np.hanning(40);return np.concatenate([o,x])  # Marke am Anfang: gleicht den Vorlauf der Decoder aus
S={'regen':('b_rain.ogg',18,60,.12),'schauer':('esc/rain__4-166661-A-10.wav',4.2,50,.13),'wind':('b_wind.ogg',14,60,.12),'wellen':('b_waves.ogg',22,60,.11),'bach':('b_stream.ogg',12,90,.1),'voegel':('b_birds.ogg',24,500,.07),'nacht':('b_summer-night.ogg',14,400,.06),'feuer':('b_fireplace.ogg',14,60,.09),'stadt':('b_city.ogg',14,50,.09),'menge':('b_coffee-shop.ogg',14,140,.09)}
aus={'s':{},'e':{}}
for n,(f,L,h,z) in S.items():
    x=hp(lade(Q+f),h);D=len(x)/R;b=min(1.5,D*.12);L=min(L,D-b-.1);e=20*np.log10(rms(x,R//10));w=int((L+b)*10);c=[(e[i:i+w].std()+.3*(e[i:i+w].max()-np.median(e[i:i+w])),i) for i in range(0,max(1,len(e)-w),5)];i=min(c)[1]*R//10
    y=x[i:i+int((L+b)*R)];B=int(b*R);N=len(y)-B;t=np.linspace(0,np.pi/2,B);o=y[:N].copy();o[:B]=y[:B]*np.sin(t)+y[N:N+B]*np.cos(t);o*=z/np.sqrt((o**2).mean());pk=np.abs(o).max();o=np.tanh(o*1.0) if pk>1 else o
    v=int(.25*R);mp3(klick(np.concatenate([o[-v:],o,o[:v]])),n);aus['s'][n]=[round(.2+.25,4),round(N/R,4)];print(n,round(D,1),'s ->',round(N/R,1),'Unruhe',round(min(c)[0],1),'Spitze',round(pk,2))
# Klasse: (Anzahl, längste Dauer, Hochpass, Lautheit, Abfall in dB bis zum Ende)
E={'donner':('thunderstorm',4,7,25,.2,34),'holz':('door_wood_knock',6,.4,60,.2,26),'saege':('hand_saw',3,1.5,150,.12,30),'ksaege':('chainsaw',2,2.2,80,.12,30),'schritt':('footsteps',6,.32,70,.14,24),'hund':('dog',3,.7,90,.16,30),'katze':('cat',2,1.2,200,.14,30),'kuh':('cow',3,2.2,70,.15,30),'schaf':('sheep',3,1.3,150,.15,30),'schwein':('pig',2,.9,100,.14,28),'hahn':('rooster',2,2.4,250,.15,32),'huhn':('hen',3,1.1,250,.13,28),'frosch':('frog',1,1.2,250,.12,26),'kraehe':('crow',2,1.1,400,.13,28),'glocke':('church_bells',1,4.6,90,.15,40),'lachen':('laughing',3,1.6,150,.13,30),'klatschen':('clapping',2,2.8,200,.12,30),'baby':('crying_baby',2,1.8,250,.12,30),'husten':('coughing',3,.7,120,.14,28),'schnarch':('snoring',2,1.8,60,.12,30),'tuer':('door_wood_creaks',3,1.0,150,.12,28),'wasser':('pouring_water',3,1.3,150,.12,30),'platsch':('water_drops',3,.5,200,.13,30),'glas':('glass_breaking',2,1.2,300,.13,36),'rakete':('fireworks',4,1.7,50,.18,36),'hupe':('car_horn',2,.8,150,.12,30),'sirene':('siren',1,4,250,.12,40),'heli':('helicopter',1,3.6,45,.13,40),'jet':('airplane',1,4.8,50,.13,40),'zug':('train',1,4,50,.13,40),'motor':('engine',1,2.6,45,.13,40)}
sp=[];pos=.3;nach=[]
for n,(k,m,L,h,z,ab) in E.items():
    C=[]
    for f in glob.glob(Q+f'esc/{k}__*.wav'):
        x0=lade(f);x=hp(x0,h);q=R//100;e=20*np.log10(rms(x,q));e0=e[e>-95]
        if len(e0)<20:continue
        i=int(e.argmax());cl=(np.abs(x0)>.985).mean()
        lang=L>2.4
        if lang and k!='thunderstorm':
            w=int(L*100);
            if len(e)<=w:continue
            g=[(np.mean(e[j:j+w]<-60),e[j:j+w].std(),j) for j in range(0,len(e)-w,10)];g=min(g);a,b=g[2],g[2]+w;sc=20-g[1]*2-g[0]*60-cl*800
        else:
            a=i
            while a>0 and i-a<(60 if L>.6 else 12) and e[a]>e[i]-(22 if L>.6 else 16):a-=1
            a=max(0,a-1);b=i+1;st=0
            while b<len(e) and b-a<L*100:
                st=st+1 if e[b]<e[i]-ab else 0
                b+=1
                if st>12:break
            sc=min(55,e[i]-np.percentile(e0,15))-cl*900-(12 if (b-a)<L*18 else 0)
        C.append((sc,f,a*q,b*q,x))
    C.sort(key=lambda c:-c[0]);used=set();aus['e'][n]=[]
    for sc,f,a,b,x in C:
        i=os.path.basename(f).split('-')[1]
        if i in used or len(aus['e'][n])>=m:continue
        used.add(i);y=x[a:b].copy();F=int(min(.35,.3*len(y)/R)*R);y[-F:]*=np.cos(np.linspace(0,np.pi/2,F))**2;s=int(.004*R) if L<=2.4 or n=='donner' else int(.25*R);y[:s]*=np.linspace(0,1,s);r=np.sort(rms(y,R//50))[-max(3,len(y)//(R//50)//3):].mean();y*=min(z/r*1.6,.97/np.abs(y).max());aus['e'][n].append([round(pos,4),round(len(y)/R,4)]);sp+=[y,np.zeros(int(.09*R))];pos+=len(y)/R+int(.09*R)/R;nach.append((n,os.path.basename(f)))
    print(n,len(aus['e'][n]),[round(c[0]) for c in C[:m]],[l[1] for l in aus['e'][n]])
mp3(klick(np.concatenate(sp)),'einzel','80k');print('Einzelklänge',round(pos),'s')
json.dump(aus,open(Z+'plan.json','w'),separators=(',',':'));np.save('/tmp/einzel.npy',np.concatenate([np.zeros(int(.3*R))]+sp).astype('f4'))
# Nachweis
t=open(glob.glob(Q+'*LICENSE')[0]).read();lic={m[1]:(m[2],m[3],m[4],m[5]) for m in re.finditer(r'\[(\d-\d+-\w)\.ogg\]: clip derived from (.*?) \((http\S+)\) by (.*?) \[(.*?)\]',t)};o=['# Klänge','','Alle Aufnahmen sind frei nutzbar. Danke an alle, die sie bereitgestellt haben.','','## Umgebung (Auswahl aus [Blanket](https://github.com/rafaelmardojai/blanket))','']
for l in open(Q+[f for f in os.listdir(Q) if f.startswith('f6836')][0]):
    if re.match(r'\| \[(Birds|City|Coffee|Fire|Rain|Summer|Stream|Waves|Wind)',l):c=[a.strip() for a in l.strip().strip('|').split('|')];o.append(f'- {c[0]} von {c[1]}, {c[3]}, gekürzt und gefiltert')
nach.append(('schauer','rain__4-166661-A-10.wav'))
o+=['','## Einzelklänge (nur CC0-Aufnahmen von freesound.org, ausgewählt über [ESC-50](https://github.com/karolpiczak/ESC-50), K. J. Piczak)','']
for n,f in nach:
    L=lic.get(re.sub(r'-\d+\.wav$','',f.split('__')[1]));o.append(f'- {n}: [{L[0]}]({L[1]}) von {L[2]}, {L[3]}' if L else f'- {n}: {f}')
open('/home/claude/dorf/game/KLAENGE.md','w').write('\n'.join(o)+'\n')
