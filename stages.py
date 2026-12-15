"""Reusable instanced geometry pipeline, with sun shadow and a style pass."""
import re,moderngl as gl
from functools import lru_cache
class Stage:
    def __init__(self,film):
        self.film=film
        self.g=g=film.g
        from film import src
        self.src=src
        tex=g.texture(film.hi,4,dtype='f2')
        tex.repeat_x=tex.repeat_y=False
        self.main=g.framebuffer([tex],g.depth_renderbuffer(film.hi))
        self.sun=g.depth_texture((2048,2048))
        self.sun.compare_func=''
        self.sun.repeat_x=self.sun.repeat_y=False
        self.sun.filter=(gl.NEAREST,gl.NEAREST)
        self.shadow=g.framebuffer(depth_attachment=self.sun)
    @lru_cache(maxsize=16)
    def make(self,name):
        src=self.src
        mod=__import__(name)
        layers=mod.layers()
        prog=self.g.program(vertex_shader='#version 430\n#define VERTEX\n'+src('common.glsl')+src('camera.inc')+src(name+'.vert'),
                            fragment_shader='#version 430\n#define PARTICLE\n'+src('common.glsl')+src('camera.inc')+src(name+'.frag'))
        vaos=[]
        for count,stream in layers:
            vbo=self.g.buffer(stream.tobytes())
            vao=self.g.vertex_array(prog,[(vbo,'3f 3f 3f 3f','point','normal','uvMat','pivot')],skip_errors=True)
            vaos.append((count,vao))
        names=re.findall(r'uniform sampler2D art_(\w+);',src(name+'.vert')+src(name+'.frag'))
        inputs={'randoms':self.film.noise}
        inputs.update({'art_'+n:self.film.texture(n) for n in names})
        return prog,vaos,inputs
    def shot(self,name,fbo,u,base,post=None,shadows=True):
        from film import params,bind
        g=self.g
        prog,vaos,inputs=self.make(name)
        self.main.use()
        self.main.clear()
        if base:self.film.draw(base,self.main,**u)
        g.enable(gl.DEPTH_TEST)
        params(prog,res=self.main.size,**u)
        for shadow in ([1,0] if shadows else [0]):
            if shadow:
                self.shadow.use();self.shadow.clear()
            else:self.main.use()
            params(prog,shadowPass=shadow)
            bind(prog,dict(inputs,shadowMap=self.film.noise if shadow else self.sun))
            for j,(count,v) in enumerate(vaos):
                params(prog,layer=j)
                v.render(instances=count)
        g.disable(gl.DEPTH_TEST)
        if post:self.film.draw(post,fbo,texs={'original':self.main.color_attachments[0]},**u)
        else:g.copy_framebuffer(fbo,self.main)
scenes={
    'jubilee':('popup','setback'),
    'fold':('popup','setback'),
    'drafting':('sharpen','indigo'),
    'study':('sharpen','indigo'),
    'cedar':('vault','lantern','rays'),
    'pencil':('tram3','ride'),
    'flock':('murmur','blush',None,False),
    'transfer':('ceramics','parade','woodcut'),
    'china':('ceramics','parade','woodcut'),
}
