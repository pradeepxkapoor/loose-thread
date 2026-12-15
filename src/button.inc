// Four-hole button, in the op-art study and again as an offset halftone print.
vec3 buttonFace(vec2 q,vec3 ink,vec3 red,vec3 bright,vec3 gap,float printK){
 float d=length(q);
 vec2 a=abs(q)-vec2(.241);
 float r=length(a);
 vec3 c=red*(1.-.14*q.x+.19*q.y);
 c=mix(c,ink,ease(.944,.965,d));
 c=mix(c,ink,ease(.032,.007,abs(d-.729))*.861);
 c=mix(c,bright,.71*ease(.039,.0,abs(d-.811))*sat(q.y-q.x));
 c=mix(c,bright,.71*ease(.032,.009,abs(d-.754))*sat(q.x-q.y));
 c=mix(c,ink,ease(.162,.151,r));
 c=mix(c,gap,ease(.117,.108,r));
 float stitch=seg(vec2(abs(q.x),q.y),vec2(.241,-.234),vec2(.241,.234));
 c=mix(c,rgb(0x571132),ease(.079,.069,stitch));
 c=mix(c,bright*(.92+.141*cos(q.y*107.+q.x*42.)),ease(.06,.052,stitch));
 c+=vec3(.49,.35,.21)*gauss((d-.897)*27.)*pow(sat(q.y-q.x-.23),5.);
 float dots=length(fract(rot(.27)*q*19.)-.5);
 c=mix(c,ink,printK*.47*ease(.31,.27,dots)*sat(.57+q.x-q.y));
 return c;
}
