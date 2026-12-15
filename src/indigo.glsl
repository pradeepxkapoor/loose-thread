#include "clockwork.inc"
vec3 scene(vec2 p){
 float sec=T-50.;
 vec3 c=mix(rgb(0x07142a),rgb(0x247682),.23+.767*ease(.877,.1,length(p)));
 c+=.081*(fb(p*7.+T*.12)-.5);
 float f=fb(p*169.);
 vec2 z=p+.002*(nx(p*246.)-.5);
 float r=angleSweep();
 vec2 o=vec2(-.136,.045);
 vec2 u=(z-o)/.337;
 vec3 paper=rgb(0xf5edde)*(.924+.136*f);
 vec2 grid=abs(fract(z*29.)-.5);
 paper-=vec3(.074,.029,.016)*ease(.463,.5,max(grid.x,grid.y));
 float alpha=drawing(u,36.,.0093,r);
 vec3 s=rgb(0x252334);
 float k=ease(-.317,.251,sin(sec*3.82));
 float ink=drawing((z-o-vec2(.486,.0))/.177,18.,.012,TAU*ease(.23,1.04,sec));
 ink+=drawing((z-o-vec2(.58,-.344))/.213,24.,.0093,TAU*ease(.72,1.36,sec));
 ink+=drawing((z-o-vec2(-.477,-.27))/.241,25.,.008,TAU*ease(.844,1.621,sec));
 ink+=drawing((z-o-vec2(-.573,.173))/.263,30.,.009,TAU*ease(.071,1.24,sec));
 float construct=(fineLine(length(u)-1.,.0014)+fineLine(length(u)-.73,.0014)+fineLine(u.y,.0013))*ease(-.303,.287,sec);
 paper=mix(paper,rgb(0xad2a16),sat(construct)*.69);
 paper=mix(paper,s,sat(ink+alpha)*(.7+.457*f));
 paper=mix(paper,rgb(0xc8231a),fineLine(.1-length(u),.009)*ease(.85,1.23,sec));
 float reveal=ease(-.38,.17,sec+.29*p.x+.314*(fb(p*5.)-.5));
 vec2 tip=drawingPoint()+vec2(.057,-.082);
 vec2 a=rot(-.77)*(p-tip);
 float shadow=gauss(a.y*9.)*ease(.0,.171,a.x)*ease(1.81,.48,a.x);
 paper*=1.-.26*shadow*(1.-ease(1.54,1.94,sec));
 return mix(c,paper,reveal);
}
