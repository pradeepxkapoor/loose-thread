uniform sampler2D A;
uniform int mode;
void main(){
 vec2 d=.36/res;
 vec3 c=texture(A,vUV).rgb*.2;
 for(int i=0;i<8;i++)c+=.1*texture(A,vUV+d*dir(TAU*float(i)/8.+.23)).rgb;
 if(mode==0)c=max(c-.45,vec3(0.))*.78+c*.11;
 frag=vec4(c,1);
}
