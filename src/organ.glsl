#include "clockwork.inc"
vec3 glassTile(vec2 q,float id){
 float k=mod(floor(id),9.);
 const int pal[9]=int[9](0x124bb8,0x079e95,0x83c7c5,0x073559,0x022076,0xe82e08,0xf9800b,0xedb31e,0xc71e3e);
 vec3 col=rgb(pal[int(k)]);
 vec2 m=q+vec2(33.*id);
 float f=fb(m*27.)+.267*fb(m*233.);
 col*=.53+.86*f;
 col+=.087*gauss((f-.46)*17.);
 return col;
}
vec3 lead(vec3 c,float d,float w){
 c=mix(c,rgb(0x070e20),1.-ease(w-.0004,w+.001,abs(d)));
 c+=vec3(.497,.264,.093)*gauss((d-.65*w)*2.74/w);
 return c;
}
vec3 metalWheel(vec3 back,vec2 p,float r,float ang,float teeth,float id){
 vec2 q=rot(ang)*p/r;
 float z=length(q);
 float a=atan(q.y,q.x);float A=a*teeth/TAU;
 float rim=z-tooth(q,teeth,.067)-.938;
 if(rim>.147)return back;
 float shadow=length(q+vec2(-.012,.033))-.956-tooth(q,teeth,.061);
 float f=abs(fract(A*.1666667)-.5);
 float spoke=(f-.067)*z;
 float hull=max(rim,min(min(.804-z,spoke),z-.262));
 vec3 bright=vec3(1.146,.819,.344);
 vec3 brass=mix(rgb(0x83351a),vec3(.983,.716,.274),.73+.32*cos(5.*a+ang*3.));
 brass+=vec3(.163,.162,.155)*sin(a*11.+1.2*ang);
 brass*=.837+.192*fb(q*78.)+.124*sin(z*83.+a*2.);
 brass+=.46*bright*gauss((hull+.016)*183.);
 vec3 metal=brass;
 float j=floor(A/3.);
 float u=fract(A/3.);
 float panel=z-.869;
 float glass=max(abs(panel)-.04,abs(u-.5)-.406);
 vec3 color=glassTile(q,id+j);
 metal=mix(metal,color,ease(.009,.0,glass));
 metal=lead(metal,glass,.0061);
 float angle1=abs(fract(A/6.)-.5);
 float bar=length(vec2(z-.543,spoke*1.72+.063));
 metal=mix(metal,glassTile(q,id+2.),ease(.035,.029,angle1)*ease(.27,.307,z)*ease(.807,.761,z));
 metal=lead(metal,z-.923,.0048);
 metal=lead(metal,z-.792,.0061);
 metal=lead(metal,z-.239,.013);
 float pivot=length(vec2(z-.167,(fract(A/4.)-.5)*.112));
 metal=mix(metal,brass*.553,ease(.019,.012,pivot));
 metal+=.471*gauss(pivot*93.);
 vec3 jewel=mix(rgb(0x55081d),rgb(0xff3b10),sat(.57+4.7*q.x-4.*q.y));
 jewel+=gauss(length(q-vec2(-.036,.039))*49.);
 metal=mix(metal,jewel,ease(.113,.098,z));
 metal=lead(metal,z-.111,.009);
 float window=ease(.312,.338,z)*ease(.803,.742,z)*ease(.087,.107,f);
 vec3 insert=glassTile(q,floor(A/6.)+id+6.);
 insert*=.972+.196*sin(36.*z+f*4.);
 float s=abs(fract(A/6.*4.+.146*sin(z*8.))-.5);
 insert=lead(insert,(s-.48)*.251,.004);
 insert=lead(insert,z-.61+.039*cos(2.*PI*f*2.),.006);
 float holes=ease(.12,.136,bar);
 back=mix(back,back*.47+insert*.68,window*holes);
 back*=1.-.647*ease(.049,-.009,shadow)*ease(.13,.0,hull);
 return mix(back,metal,ease(-.004,.001,-hull));
}
vec3 scene(vec2 p){
 float clock=t;
 float drift=ease(-.31,4.39,t);
 vec2 z=rot(-.511+.79*drift)*p*(1.04+.36*sin(t*.951));
 vec2 q=z+vec2(-.663+1.46*drift,.168*cos(t*2.1));
 vec2 w=rot(.652)*(z*.63+q*.25);
 vec2 f=fract(w*vec2(4.76,5.6))-.5;
 float x=floor(w.x*4.76);
 float id=floor(w.y*5.6)+x;
 float shell=length(f)-.431;
 vec3 tile=glassTile(w,mod(id,4.));
 tile=mix(tile,glassTile(w,id+3.),ease(.11,.0,shell));
 tile=lead(tile,shell*.25,.0047);
 tile=lead(tile,(max(abs(f.x),abs(f.y))-.5)*.26,.008);
 float light=0.331+.423*sq(cos(w.y*11.-2.1*t));
 vec3 c=tile*light;
 c=metalWheel(c,q+vec2(.093,.594),.365,1.7888*t,30.,5.);
 c=metalWheel(c,q-vec2(.19,.246),.551,-1.118*t,48.,1.);
 c=metalWheel(c,q-vec2(-.747,.033),.441,1.491*t,36.,4.);
 c=metalWheel(c,q-vec2(-1.262,.411),.227,-2.976*t,18.,2.);
 c=metalWheel(c,q-vec2(-.873,-.664),.284,-2.236*t,24.,1.);
 c=metalWheel(c,q-vec2(.582,-.429),.255,2.236*t,24.,7.);
 c=metalWheel(c,q-vec2(1.196,-.128),.439,-1.491*t,36.,3.);
 c=metalWheel(c,q-vec2(.92,.488),.25,2.236*t,24.,7.);
 // Glazed pendulum rotating in the foreground.
 vec2 pend=rot(-.507*sin(t*PI+.16))*(q-vec2(.1,1.05));
 float b=max(abs(pend.x)-.023,-pend.y-1.35);
 c=lead(mix(c,rgb(0xad732b),aa(b)),b,.005);
 vec2 v=pend+vec2(0,1.35);
 float r=length(v);
 c=mix(c,rgb(0xf8c25c)*(.74+.244*sin(14.*r)),aa(r-.213));
 c=mix(c,glassTile(v,6.)+.37*c,aa(r-.182));
 c=lead(c,r-.18,.006);c=lead(c,r-.213,.006);
 c+=vec3(.938,.672,.391)*gauss((v.x+.073)*36.)*gauss(v.y*8.)*aa(r-.163);
 c*=.81+.46*gauss(1.5*length(q-vec2(.48,.24)*sin(2.*t)));
 c+=vec3(.452,.618,.77)*pow(max(.0,sin(5.*p.x+2.7*t+2.1*p.y)),14.)*.542;
 return c;
}
