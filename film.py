"""LOOSE THREAD. Offline timeline, layered GPU renderer and film-out."""
from pathlib import Path
import os,sys
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
import localdeps
import argparse,time,subprocess,re
from math import gcd
import numpy as np
import moderngl as gl
from PIL import Image
import imageio_ffmpeg
from functools import lru_cache
# In point (s), shot, transition into it, overlap radius (s), bloom strength, grain
cut=[
 (0,'thread','cut',0,.105,.015),
 (4,'ink','ink',.59,.053,.039),
 (8,'laces','paint',.48,.13,.019),
 (11.5,'transfer','whorl',.42,.06,.027),
 (14,'china','surf',.48,.12,.017),
 (18,'flock','deep',.49,.133,.017),
 (22,'film','bubble',.42,.19,.012),
 (24,'storm','iris',.39,.198,.012),
 (28,'riley','stripe',.31,.04,.014),
 (30,'primary','circles',.32,.05,.032),
 (32,'toys','iris',.33,.09,.023),
 (34,'pop','blast',.26,.06,.031),
 (36,'rail','pixels',.35,.09,.009),
 (40,'pencil','pixels',.48,.14,.017),
 (44,'cedar','city',.43,.164,.015),
 (48,'study','cutwood',.42,.148,.015),
 (50,'drafting','cut',.16,.062,.025),
 (52,'specimen','paint',.43,.05,.036),
 (56,'organ','shutter',.5,.24,.02),
 (60,'jewel','petal',.54,.105,.024),
 (64,'brush','paint',.53,.11,.033),
 (68,'oil','whorl',.43,.095,.019),
 (70,'press','shutter',.29,.052,.03),
 (72,'tuft','circles',.29,.136,.016),
 (74,'poppy','petal',.35,.06,.026),
 (76,'cloud','surf',.32,.16,.025),
 (78,'arches','shutter',.31,.15,.017),
 (80,'fold','paint',.31,.11,.013),
 (82,'jubilee','cut',.06,.136,.016),
 (86.21,'home','stitch',.218,.109,.016)]
effects=['cut','burn','ink','whorl','surf','deep','bubble','blaze','stripe','circles','iris','blast','pixels','shutter','scan','speed','petal','paint','city','cutwood','stitch']
def src(file):
    s=Path('src',file).read_text(encoding='utf-8-sig')
    return re.sub(r'#include "(.*?)"',lambda m:src(m[1]),s)
def bind(prog,tex,idx=0):
    for i,(name,v) in enumerate(tex.items(),idx):
        if name in prog:
            v.use(i)
            prog[name].value=i
def params(prog,**kw):
    for k,v in kw.items():
        if k in prog: prog[k].value=v
VERT="""#version 430
out vec2 vUV;
void main(){vUV=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));gl_Position=vec4(vUV*2.-1.,0.,1.);}"""
class Film:
    def __init__(self,w=1920,scale=1):
        self.size=(w,w*9//16)
        self.hi=tuple(int(n*scale) for n in self.size)
        self.g=g=gl.create_standalone_context(require=430)
        print(g.info['GL_RENDERER'],self.hi,flush=True)
        g.enable(gl.PROGRAM_POINT_SIZE)
        def target(size,dt='f2'):
            tx=g.texture(size,4,dtype=dt)
            tx.repeat_x=tx.repeat_y=False
            return g.framebuffer([tx])
        self.ab=[target(self.hi) for _ in range(2)]
        self.mix=target(self.hi)
        self.raw=target(self.hi)
        self.sum=target(self.size)
        self.down=[target((max(1,self.size[0]>>i),max(1,self.size[1]>>i))) for i in range(1,7)]
        self.out=target(self.size,'f1')
        self.noise=g.texture((512,512),4,np.random.default_rng(1107).integers(256,size=(512,512,4),dtype=np.uint8).tobytes())
        self.noise.build_mipmaps()
    @lru_cache(maxsize=68)
    def texture(self,name):
        with Image.open('art/'+name+'.png') as im:
            Image.MAX_IMAGE_PIXELS=None
            x=im.convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            tx=self.g.texture(x.size,4,x.tobytes())
        tx.build_mipmaps()
        tx.repeat_x=tx.repeat_y=False
        return tx
    @lru_cache(maxsize=80)
    def program(self,stage,pt=False):
        vert=('#version 430\n#define VERTEX\n'+src('common.glsl')+'\n'+src(stage+'.vert')) if pt else VERT
        fs=src(stage+('.frag' if pt else '.glsl'))
        fs='#version 430\n'+ ('#define PARTICLE\n' if pt else '')+src('common.glsl')+'\n'+fs
        if not pt and 'void main()' not in fs:
            fs+='\nvoid main(){vec2 q=vUV+offset/res; frag=vec4(max(vec3(0),scene((q-.5)*aspect)),1);}'
        try:
            p=self.g.program(vertex_shader=vert,fragment_shader=fs)
        except Exception:
            Path('work/shader.frag').write_text(fs)
            Path('work/shader.vert').write_text(vert)
            raise
        v=self.g.vertex_array(p,[])
        names=re.findall(r'uniform sampler2D art_(\w+);',fs+vert)
        return p,v,names
    def draw(self,name,target,texs=None,points=0,**kw):
        target.use()
        p,v,names=self.program(name,points>0)
        params(p,res=target.size,**kw)
        tx={'randoms':self.noise}
        if texs:tx.update(texs)
        tx.update({'art_'+n:self.texture(n) for n in names})
        bind(p,tx)
        v.render(mode=gl.POINTS if points else gl.TRIANGLES,vertices=points or 3)
    def carpet(self,u,fbo):
        g=self.g
        if not hasattr(self,'carpets'):
            self.carpets=[g.framebuffer([f.color_attachments[0]],g.depth_renderbuffer(self.hi)) for f in self.ab]
        fb=self.carpets[self.ab.index(fbo)]
        fb.use()
        fb.clear(.056,.017,.088,1.,depth=1.)
        g.enable(gl.DEPTH_TEST)
        p,v,_=self.program('plush',True)
        params(p,res=fbo.size,**u)
        bind(p,{'randoms':self.noise,'art_runner':self.texture('runner')})
        v.render(mode=gl.LINES,vertices=8*1060000)
        g.disable(gl.DEPTH_TEST)
    def shot(self,n,t,fbo,off):
        start,name,*_=cut[n]
        u=dict(T=t,t=t-start,duration=(cut[n+1][0] if n+1<len(cut) else 90)-start,offset=off)
        if name=='tuft':return self.carpet(u,fbo)
        extras={}
        from stages import scenes,Stage
        if name in scenes:
            if not hasattr(self,'stage'):self.stage=Stage(self)
            mesh,*args=scenes[name]
            self.stage.shot(mesh,fbo,u,*args)
            return
        if name=='arches':
            self.draw(name,self.raw,texs=extras,**u)
            self.draw('draft',fbo,texs={'original':self.raw.color_attachments[0]},**u)
        else:
            self.draw(name,fbo,texs=extras,**u)
        for layer,count in particles.get(name,[]):
            self.g.enable(gl.BLEND)
            self.g.blend_func=gl.ONE,gl.ONE
            self.draw(layer,fbo,points=count,**u)
            self.g.disable(gl.BLEND)
    def frame(self,t,aa=1,shutter=.48,single=None):
        i=max(j for j,x in enumerate(cut) if x[0]<=t)
        b=i+1 if i+1<len(cut) and t>=cut[i+1][0]-cut[i+1][3] else i
        start,_,effect,h,_,_=cut[b]
        active=single==None and b>0 and abs(t-start)<=h
        a=b-1 if active else (i if single==None else single)
        if not active:b=a
        loop=t>=88.65 and single is None
        if loop:
            active=True
            a,b=len(cut)-1,0
            start,h,effect=89.25,.6,'cut'
        self.sum.clear()
        # Coprime strides separate motion time from the two pixel axes.
        ax=next(i for i in range(max(1,round(aa*.32)),aa+1) if gcd(i,aa)==1)
        ay=next((i for i in range(max(1,round(aa*.76)),0,-1) if gcd(i,aa)==1 and i!=ax),1)
        if aa==16:ax,ay=5,7
        if aa in (4,8):ax,ay=3,1
        for k in range(aa):
            s=t+shutter*((k+.5)/aa-.5)/60
            off=(0.,0.) if aa==1 else ((((k*ax)%aa+.5)/aa-.5),(((k*ay+aa//3)%aa+.5)/aa-.5))
            self.shot(a,s,self.ab[0],off)
            if active:
                self.shot(b,s-90. if loop else s,self.ab[1],off)
                f=float(np.clip((s-start)/h*.5+.5,0,1))
                self.draw('join',self.mix,{'A':self.ab[0].color_attachments[0],'B':self.ab[1].color_attachments[0]},phase=f,mode=effects.index(effect),T=s)
                base=self.mix
            else:
                f=0.;base=self.ab[0]
            self.g.enable(gl.BLEND)
            self.g.blend_func=gl.ONE,gl.ONE
            self.draw('sum',self.sum,{'A':base.color_attachments[0]},gain=1./aa)
            self.g.disable(gl.BLEND)
        last=self.sum
        pyramid={'A':last.color_attachments[0]}
        for j,x in enumerate(self.down):
            self.draw('blur',x,{'A':last.color_attachments[0]},mode=j)
            last=x
            pyramid['b'+str(j)]=last.color_attachments[0]
        glow,grain=[cut[a][q]*(1-f)+cut[b][q]*f for q in (4,5)]
        self.draw('grade',self.out,pyramid,T=t,glow=glow,grain=grain)
        return self.out.read(components=3,alignment=1)
particles={}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('times',nargs='*',type=float)
    parser.add_argument('-w',type=int,default=960)
    parser.add_argument('--scale',type=float,default=1)
    parser.add_argument('--aa',type=int,default=1)
    parser.add_argument('--shutter',type=float,default=.48)
    parser.add_argument('--shot')
    parser.add_argument('--movie')
    parser.add_argument('--fps',type=int,default=60)
    parser.add_argument('--crf',type=int,default=15)
    parser.add_argument('--preset',default='fast')
    parser.add_argument('--score',default='work/music.wav')
    parser.add_argument('--from-sec',type=float,default=0.)
    parser.add_argument('--end',type=float,default=90.)
    opts=parser.parse_args()
    for name in ['work','proof','art']:Path(name).mkdir(exist_ok=True)
    f=Film(opts.w,opts.scale)
    def render(t):return f.frame(t,opts.aa,opts.shutter,single)
    single=[x[1] for x in cut].index(opts.shot) if opts.shot else None
    before=time.perf_counter()
    if opts.movie:
        cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','warning','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','%dx%d'%f.size,'-framerate',str(opts.fps),'-i','pipe:0']
        if Path(opts.score).is_file():
            cmd+=['-ss',str(opts.from_sec),'-t',str(opts.end-opts.from_sec),'-i',opts.score,'-c:a','aac','-b:a','320k']
        cmd+=['-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-metadata','title=LOOSE THREAD','-metadata','comment=An animated short made with code and an original synthesized score.','-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709:keyint=120','-threads','8','-crf',str(opts.crf),'-preset',opts.preset,'-movflags','+faststart+write_colr',opts.movie]
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        try:
            for j in range(round(opts.from_sec*opts.fps),round(opts.end*opts.fps)):
                proc.stdin.write(render(j/opts.fps))
                if j%opts.fps==0: print('frame',j,'elapsed',round(time.perf_counter()-before,2),flush=True)
        finally:
            proc.stdin.close()
            if proc.wait(): raise RuntimeError("Encoding failed")
    else:
        for t in opts.times:
            file='proof/%06.2f.jpg'%t
            im=Image.frombytes('RGB',f.size,render(t))
            im.save(file,quality=96,subsampling=0)
            print(file,round(time.perf_counter()-before,3),flush=True)
if __name__=='__main__':main()
