uniform sampler2D A;
uniform float gain;
void main(){vec3 c=texture(A,vUV).rgb;frag=vec4(clamp(c,0.,5.)*gain,1.);}
