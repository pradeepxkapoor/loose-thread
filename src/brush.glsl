uniform sampler2D art_bristle;
uniform sampler2D art_grove;
vec3 wet(vec3 col,vec2 p,float start,float mid,float r,vec3 tone,float index){
 float y=p.y-start;
 float h=1432.*ease(.0,2.033,t-index*.15);
 if(y< -22.||y>h+31.)return col;
 float b=fb(vec2(p.x*.047,p.y*.012-t*4.));
 float a=(p.x-mid)+51.*sin(y*.0064+index)*ease(0.,521.,y)+6.*sin(y*.037);
 float z=a/(r*(1.36-.68*ease(0.,370.,y)+.12*sin(index+7.3*t+y*.019)));
 float top=h+44.*cos(a*.025)+69.*b;
 float flow=max(abs(z)-.914-.118*b-.071*sin(.051*y-8.*t), (y-top)*.01);
 float shine=n2(vec2(1.92*z,y*.029-t*6.));
 vec3 c=mix(tone,rgb(0xffeec6),.024+.35*sq(b)+.136*shine);
 c+=.485*ease(.144,.039,abs(z-.558+.075*sin(6.*t+y*.032)+.093*b));
 c+=.274*gauss((.94-abs(z))*12.)*shine;
 c+=.12*cos(z*4.5+1.2*shine)+.057*sin(32.*z+5.*b);
 return mix(col,c,ease(.044,-.06,flow)*ease(-23.,31.,y));
}
vec3 scene(vec2 p){
 vec2 w=p-.07*t;
 float g=fb(w*5.83);
 vec3 sky=mix(rgb(0x006a88),rgb(0x0ca6c1),ease(-.15,.38,p.y+g*.27));
 sky=mix(sky,rgb(0xffeca1),ease(.34,-.14,p.y+.32*(fb(w*vec2(5.,16.))-.5)));
 sky*=.933+.126*fb(w*167.);
 float show=ease(.13,2.26,t);
 float size=1443.+162.*sin(t*1.157)-254.*ease(2.97,4.41,t);
 float angle=.44-.56*ease(-.26,2.53,t)+.04*sin(t*3.19);
 vec2 a=rot(-angle)*(p-vec2(.051*cos(t*2.42),.05-.013*t))*size;
 vec2 q=vec2(a.x,-a.y)+vec2(1100,1169.-303.*show-179.*ease(2.84,4.27,t));
 vec2 tex=q;
 tex.x+=16.*cos(t*3.26+tex.x*.008)*ease(1260.,740.,tex.y);
 tex+=1.79*(nx(tex*.24)-.5);
 vec4 bristle=stamp(art_bristle,min(tex,vec2(2260.,2071.))*vec2(1.,-1.)/vec2(2200.,2080.)+vec2(0,1));
 vec3 c=sky;
 // Palette-knife strokes at the edges.
 for(int j=0;j<4;j++){
    float k=float(j);
    vec2 d=rot(.32-.28*k)*(p+vec2((j%2==1?.777:-.818),.038+.31*cos(k*4.17+t*1.1)))+vec2(.05*sin(2.*t+k),0);
    float h=fb(d*vec2(56.,8.)+k);
    float r=length(d*vec2(1.53,.611))-.204;
    vec3 pigment=j==1?rgb(0xf78319):j==2?rgb(0xff3852):j==3?rgb(0x02455d):rgb(0x183b64);
    pigment=mix(pigment,vec3(.99,.73,.47),.5*sq(h));
    c=mix(c,pigment,ease(.13,.117,r+.291*(h-.57)+.027*n2(d*vec2(541.,17.))));
 }
 c=over(c,bristle);
 float growth=ease(.163,1.79,t+.43*(q.x/1100.-1.)+.146*fb(tex*.034));
 vec2 z=q;
 z.y=(q.y-889.)/(.01+.99*growth)+889.;
 z.x+=5.7*sin(4.1*t+z.x*.05)*ease(830.,300.,z.y);
 z+=3.*(nx(z*.096+floor(t*12.)*4.)-.5);
 vec4 grove=stamp(art_grove,z*vec2(1.,-1.)/vec2(2200.,2080.)+vec2(0,1));
 grove.a*=ease(.0,.1,growth)*ease(938.,897.,z.y+19.*(n2(z*.124)-.5));
 c=over(c,grove);
 c=wet(c,q,891.,1147.,74.,rgb(0x019bbc),1.);
 c=wet(c,q,878.,1517.,29.,rgb(0xffc800),2.);
 c=wet(c,q,902.,722.,41.,rgb(0xff2616),.0);
 c=wet(c,q,869.,831.,17.,rgb(0xf77f06),3.);
 for(int i=0;i<3;i++){
    float j=float(i);
    vec2 f=(p-vec2(t*.12+j,-.233*t)*(1.+j*.41))*vec2(12.,9.);
    vec2 b=h22(floor(f));
    vec2 r=fract(f)-.18-.64*b;
    float d=length(rot(7.*t+9.*b.y)*r*vec2(1.,2.));
    vec3 pigment=b.y>.67?rgb(0xff4920):b.y>.39?rgb(0xffcb28):rgb(0xfffaf4);
    c=mix(c,pigment,ease(.013,.0,d-.113*sq(b.x))*step(.47,b.y));
 }
 c+=.114*(fb(p*vec2(216.,414.))-.5);
 return c;
}
