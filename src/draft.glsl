uniform sampler2D original;
float sample0(vec2 uv){return dot(texture(original,uv).rgb,vec3(.28,.57,.15));}
vec3 scene(vec2 p){
 vec3 c=texture(original,vUV).rgb;
 float mask=texture(original,vUV).a;
 float draft=1.-ease(.47,1.04,t-.34*p.x+.14*(fb(p*4.)-.5));
 float s=sample0(vUV);
 float edge=.0;
 for(int j=0;j<8;j++){
   vec2 d=dir(float(j)*.7854)*1.46/res;
   float e=abs(sample0(vUV+d)-s);
   edge=max(e,edge);
 }
 vec2 grid=abs(fract(p*13.+.5)-.5);
 vec3 blue=rgb(0x071d41)+vec3(.027,.12,.23)*s;
 blue+=vec3(.111,.215,.287)*ease(.017,.0,min(grid.x,grid.y));
 blue+=.086*ease(.136,.0,abs(fract((p.x+p.y)*64.)-.5))*(1.-s);
 blue+=vec3(.82,1.,1.05)*ease(.056,.216,edge);
 blue+=.085*(fb(p*310.)-.5);
 return mix(c,blue,draft*(1.-mask));
}
