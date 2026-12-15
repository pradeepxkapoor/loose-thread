"""Decode the actual delivery, check frame continuity and print proof sheets."""
import film,subprocess,sys,os
from pathlib import Path
from PIL import Image
import numpy as np
def audit(movie,fps):
    for folder in ("work", "proof"): Path(folder).mkdir(exist_ok=True)
    cmd=[film.imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-v','error','-xerror','-i',movie,'-an','-vf','scale=320:180:flags=area','-pix_fmt','rgb24','-f','rawvideo','-']
    proc=subprocess.Popen(cmd,stdout=subprocess.PIPE)
    before=None;rows=[];i=0
    changes=[x[0] for x in film.cut]+[89.25]
    picks={int(round((t+x)*fps)) for t in changes for x in [-.16,0,.16]}|{i*fps for i in range(90)}
    frames={}
    while True:
        d=proc.stdout.read(320*180*3)
        if not d: break
        f=np.frombuffer(d,np.uint8).reshape(180,320,3)
        v=f.astype('f4')
        if i in picks:frames[i]=Image.fromarray(f)
        if i==0:first=v
        change=np.abs(v-before).mean() if before is not None else 0
        rows.append((i/fps,v.mean(),v.std(),change,np.mean(v.min(2)>249)))
        before=v
        i+=1
    assert not proc.wait()
    print('Frames',i,'seam error',abs(first-before).mean())
    a=np.array(rows)
    print('Low change',a[1:,3].min(),'mean',a[1:,3].mean(),'max',a[:,3].max())
    print('Range',a[:,1].min(),a[:,1].max(),'low contrast',a[:,2].min(),'peak white',a[:,4].max())
    for j in a[:,3].argsort()[-18:][::-1]:
        print('Peak change',a[j].round(3))
    def make(k,ts,cols,rows):
        s=Image.new('RGB',(320*cols,180*rows))
        for ix,t in enumerate(ts):
            j=round(t*fps)
            if j not in frames:continue
            s.paste(frames[j],((ix%cols)*320,(ix//cols)*180))
        s.save('proof/'+k+'.jpg',quality=94)
    for j in range(5):make('reel'+str(j),list(range(18*j,18*(j+1))),3,6)
    for j in range(6):make('splice'+str(j),[z+x for z in changes[j*5+1:j*5+6] for x in [-.16,0,.16]],3,5)
    np.savetxt('work/metrics.csv',a,fmt='%.5f',delimiter=',')
    assert len(rows)==fps*90
if __name__=='__main__':audit(sys.argv[1],int(sys.argv[2]))
