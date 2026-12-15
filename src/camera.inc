vec4 view(vec3 pt,vec3 ro,vec3 to,float lens,float tilt){
 vec3 w=normalize(to-ro),u=normalize(cross(w,vec3(0,1,0))),v=cross(u,w);
 vec3 p=pt-ro;
 float d=dot(p,w);
 vec2 xy=rot(tilt)*vec2(dot(p,u),dot(p,v))*lens;
 return vec4(2.*(xy/aspect-offset/res*d),d*1.0003-.079,d);
}
vec3 lightU(vec3 L){return normalize(cross(L,vec3(0,1,0)));}
vec3 sunCoord(vec3 p,vec3 L,float bounds){
 vec3 u=lightU(L),v=cross(u,L);
 return vec3(dot(p,u)/bounds,dot(p,v)/bounds,-dot(p,L)*.028);
}
#ifndef VERTEX
uniform sampler2D shadowMap;
float visibility(vec3 p,vec3 L,float size,float bias){
 vec3 v=sunCoord(p,L,size)*.5+.5;
 if(max(abs(v.x-.5),abs(v.y-.5))>.498)return 1.;
 float k=0.;
 for(int y=-1;y<=1;y++)
 for(int x=-1;x<=1;x++){
    float h=textureLod(shadowMap,v.xy+vec2(x,y)/vec2(textureSize(shadowMap,0)),0.).r;
    k+=ease(-bias,bias,h-v.z+bias);
 }
 return k/9.;
}
#endif
