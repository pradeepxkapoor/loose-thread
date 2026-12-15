uniform sampler2D A,b0,b1,b2,b3,b4,b5;
uniform float glow,grain;
void main(){
 vec2 q=vec2(vUV.x,1.-vUV.y);
 vec3 c=texture(A,q).rgb;
 vec3 bloom=.22*texture(b0,q).rgb+.31*texture(b1,q).rgb+.31*texture(b2,q).rgb+.49*texture(b3,q).rgb+.55*texture(b4,q).rgb+.63*texture(b5,q).rgb;
 c+=glow*bloom*(1.-.35*sat(c));
 c*=1.02-.125*pow(length(q-.5)*1.41,2.6);
 c=min(c,.86)+.14*(1.-exp(-max(c-.86,0.)/.14));
 vec3 n=textureLod(randoms,(floor(gl_FragCoord.xy)+.5+floor(h3(floor(T*60.+.5)).xy*512.))/512.,0.).rgb-.5;
 c+=grain*(n.r+n.g+.28*n)*(.54+.7*sin(PI*c));
 frag=vec4(c,1);
}
