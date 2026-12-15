vec3 ink(float f){
 vec3 a=rgb(0x100d28),b=rgb(0x007f90),c=rgb(0x47c8a1),d=rgb(0xffc053),e=rgb(0xff5631),g=rgb(0xd51143),h=rgb(0xfff6c7);
 vec3 col=mix(a,b,ease(.08,.145,f));
 col=mix(col,c,ease(.211,.227,f));
 col=mix(col,h,ease(.31,.38,f));
 col=mix(col,a,ease(.398,.403,f));
 col=mix(col,d,ease(.43,.51,f));
 col=mix(col,e,ease(.585,.59,f));
 col=mix(col,g,ease(.699,.76,f));
 col=mix(col,a,ease(.83,.95,f));
 return col;
}
vec3 scene(vec2 p){
 vec2 u=rot(.33*t)*p*2.29/(1.+.34*t);
 for(int i=0;i<9;i++){
   float j=float(i);
   vec2 center=1.42*(h3(j+13.).xy-.5);
   float d=length(u-center);
   u=center+rot((1.39+.56*t)*sin(4.*j+.31*t)*gauss(d*1.36))*(u-center);
 }
 float h=fb(u*4.13+.18*t);
 float k=fb(u*6.09+vec2(h*.98,.23*t));
 float f=u.x+.26*u.y+.42*n2(2.7*u)+.43*h+.22*k+.22*t;
 float v=fb(120.*u+1.6*k);
 vec3 c=ink(fract(f*1.1));
 c=mix(c,ink(fract(f*6.6)),.71*ease(.51,.714,k));
 c=mix(c,rgb(0x0e2229),.46*(ease(.908,.969,sin(175.*f+1.84*h))));
 float l=fb(u*32.+.83*k);
 float foil=gauss(fract(f*4.)*24.);
 c=mix(c,vec3(1.,.67,.21)*(.46+v+l),foil);
 c+=.11*(v-.49);
 vec3 n=normalize(vec3(-dFdx(h),-dFdy(h),.012));
 c+=vec3(.31,.29,.22)*pow(max(0.,dot(n,normalize(vec3(-.69,.29,1.)))),21.);
 return c;
}
