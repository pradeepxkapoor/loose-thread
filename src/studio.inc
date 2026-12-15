vec3 studio(vec3 r){
 vec3 col=mix(rgb(0x141525),rgb(0xbecdda),ease(-.05,.72,r.y)*.71);
 col+=vec3(1.,.94,.85)*ease(-.32,-.83,r.y)*.92;
 col*=1.-.86*ease(.76,.85,r.x)*ease(.984,.97,r.x);
 col+=vec3(.94,.97,1.)*(.84*ease(.75,.78,r.y)+.36*gauss((r.y-.69)*8.))*ease(.16,-.25,r.z);
 col+=vec3(1.,.9,.84)*ease(-.61,-.59,r.x)*ease(-.22,-.26,r.x)*ease(.41,.46,r.y)*ease(.1,.5,r.z)*1.92;
 col+=vec3(.8,.93,1.)*ease(.065,.039,abs(r.y-.12+.18*r.x))*ease(-.32,.01,r.z)*1.13;
 col+=vec3(.94,.81,.68)*ease(.096,.069,abs(r.y+.36-.12*r.x))*ease(-.02,-.33,r.z)*1.5;
 col+=vec3(1.,.99,.95)*gauss((r.x+.92)*72.)*ease(.06,.16,r.y);
 col+=vec3(.9,.95,1.)*pow(max(dot(r,normalize(vec3(-.23,.35,1.))),0.),84.)*1.68;
 return col;
}
