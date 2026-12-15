vec3 lacquer(float k){
 const int paint[10]=int[10](0xbf190b,0x013e6b,0x058c74,0xff9630,0xe04639,0x223372,0xb90c35,0x067584,0x066558,0x261659);
 return rgb(paint[int(mod(k,10.))]);
}
vec3 cedar(vec2 uv,float id,float thin){
 float u=uv.x;
 vec2 v=vec2(51.*uv.x,uv.y*36.);
 float n=fb(v*vec2(1.,.16)+.65*fb(v*.12));
 float stria=sin(224.*u+1.31*n+.8*sin(9.*uv.y));
 float grain=.68*n+.294*n2(v*vec2(2.,.34))+.14*stria;
 vec3 c=mix(rgb(0xbb572e),rgb(0xffe7bb),.36+.711*grain);
 c+=.096*vec3(.97,1.,1.)*cos(uv.y*TAU*13.);
 float w=u+.024*fb(v*1.9)+.007*cos(uv.y*121.);
 vec3 color=lacquer(id);
 c=mix(c,color*(.57+.87*grain),ease(.822,.827,w));
 c=mix(c,color*.74,ease(.152,.116,w)*thin);
 c=mix(c,rgb(0x623326),ease(.066,.037,w)*.7);
 c+=.14*exp(-91.*abs(w-.811));
 return c;
}
