import localdeps
from pathlib import Path
from PIL import Image
import numpy as np, imageio_ffmpeg,subprocess as sp,sys
def report(name,a,b,targets,width=432):
    cfg=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-xerror','-i',name,'-an','-vf','scale=288:162:flags=area','-f','rawvideo','-pix_fmt','rgb24','-']
    proc=sp.Popen(cfg,stdout=sp.PIPE)
    n=0;prev=None;metrics=[]
    while True:
        d=proc.stdout.read(288*162*3)
        if not d:break
        pix=np.frombuffer(d,np.uint8).astype('f4').reshape(162,288,3)
        delta=np.abs(pix-prev).mean() if prev is not None else 0
        metrics.append([n/60+a,pix.mean(),pix.std(),delta,(pix.min(2)>249).mean()])
        prev=pix
        n+=1
    assert not proc.wait()
    print(name,n,'frames',n/60,'s', 'expected',round((b-a)*60))
    ar=np.array(metrics)
    print('Peak jumps')
    print(ar[ar[:,3].argsort()[::-1][:10]].round(3))
    print('Minimum motion, mean, max white',ar[1:,3].min(),ar[:,3].mean(),ar[:,4].max())
    np.savetxt('work/'+Path(name).stem+'.csv',ar,fmt='%.6f',delimiter=',')
    if targets:
        w=width;h=w*9//16;cols=3
        contact=Image.new('RGB',(cols*w,(len(targets)+cols-1)//cols*h))
        for i,t in enumerate(targets):
            d=sp.check_output([cfg[0],'-v','error','-ss',str(t-a),'-i',name,'-an','-frames:v','1','-vf',f'scale={w}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'])
            contact.paste(Image.frombytes('RGB',(w,h),d),(w*(i%cols),h*(i//cols)))
        contact.save('proof/'+Path(name).stem+'.jpg',quality=95,subsampling=0)
    assert n==round((b-a)*60)
if __name__=='__main__':report(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),list(map(float,sys.argv[4:])))
