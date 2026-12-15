float tooth(vec2 p,float n,float thickness){
 float x=fract(atan(p.y,p.x)*n/TAU+.5);
 return ease(.319,.121,abs(x-.5))*thickness;
}
float gear(vec2 p,float n){
 float r=length(p);
 float d=r-(.92+tooth(p,n,.08));
 float ring=abs(r-.891)-.079;
 float a=atan(p.y,p.x);
 vec2 z=rot(-floor(.5+a/TAU*6.)*TAU/6.)*p;
 float bar=abs(z.y-.091*sin(4.*r))-.047-.052*sq(1.-r);
 float inner=min(r-.244,bar);
 return max(.103-r,max(d,min(ring,inner)));
}
float fineLine(float d,float width){return ease(width+.79/res.y,width-.72/res.y,abs(d));}
float strokeInk(float d,float w){return ease(w+.74/res.y,w-.74/res.y,d);}
float angleSweep(){
 return ease(49.88,51.547,T)*TAU;
}
vec2 drawingPoint(){
 float k=angleSweep();
 return vec2(-.136,.045)+.337*dir(-k+PI/2.);
}
float drawing(vec2 q,float n,float w,float progress){
 float d=gear(q,n);
 float r=length(q);
 float a=atan(q.y,q.x);
 float edge=fineLine(d,w);
 edge+=fineLine(r-.874,w*.6)+fineLine(r-.173,w*.71)+fineLine(r-1.13,w*.758);
 edge+=fineLine(r-1.19,w*.32);
 edge+=fineLine(r-1.071,w*.53);
 edge+=fineLine(r-.35,w*.41);
 edge+=fineLine(r-.39,w*.51);
 float ticks=abs(sin(a*60.));
 edge+=ease(.077,.039,ticks)*ease(.076,.033,abs(r-1.166));
 edge+=ease(.066,.034,abs(sin(a*12.)))*ease(.067,.036,abs(r-.369));
 edge+=.65*max(fineLine(q.x,w*.432),fineLine(q.y,w*.432))*ease(1.54,1.11,r);
 edge+=.54*strokeInk(d,.0)*ease(.312,.052,abs(sin((q.x+.67*q.y)*126.)));
 edge+=.471*strokeInk(d,.0)*ease(.278,.04,abs(sin((q.y-.78*q.x)*88.)));
 return sat(edge)*ease(-.04,.0,progress-mod(PI*.5-a,TAU));
}
