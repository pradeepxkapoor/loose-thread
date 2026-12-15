uniform sampler2D original;
float shade(vec3 c){return dot(c,vec3(.24,.54,.22));}
vec3 scene(vec2 p){
 vec2 noisy=nx(p*411.)-.5;
 vec2 uv=vUV+.0014*noisy+.003*(nx(p*28.)-.5);
 vec4 col=texture(original,vUV);
 vec4 a=texture(original,uv);
 float lum=shade(a.rgb);
 float edge=0.;
 for(int i=0;i<8;i++){
   vec4 b=texture(original,uv+dir(float(i)*PI*.25)*1.84/res);
   edge=max(edge,abs(lum-shade(b.rgb))+4.*abs(a.w-b.w));
 }
 float k=fb(p*91.);
 vec3 paper=rgb(0xffedcf)*(.82+.31*k);
 vec3 line=rgb(0x0a2645);
 vec3 sea=rgb(0x277c98),coral=rgb(0xe64d25);
 float hot=a.r-a.b;
 vec3 f=mix(sea,paper,ease(.476,.559,lum));
 f=mix(line,f,ease(.15,.23,lum));
 f=mix(f,mix(coral,paper,ease(.713,.918,lum)),ease(.09,.23,hot));
 f=mix(f,line,ease(.16,.37,edge));
 vec2 h=p+vec2(.47*T,0.);
 float hatch=cos(h.y*438.+6.*sin(h.x*10.)+5.*k);
 f=mix(f,line,.27*ease(.5,.69,hatch)*ease(.84,.47,lum));
 f+=.115*(k-.5)+.061*noisy.r;
 float sw=ease(13.815,14.136,T+.48*p.x+.38*(fb(p*5.)-.5));
 return mix(f,col.rgb,sw);
}
