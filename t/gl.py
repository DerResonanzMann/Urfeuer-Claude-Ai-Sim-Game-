from sh import *
src=open('fxb.py').read();ns={};exec(src.split("shots([")[0],ns);L=ns['L']
js=L['nah'].replace("fr(4);","""const gl=V.r.getContext(),o=gl.drawElementsInstanced.bind(gl);const F={};gl.drawElementsInstanced=(...a)=>{gl.getError();o(...a);const e=gl.getError();if(e){const pr=gl.getParameter(gl.CURRENT_PROGRAM),n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS),u=[];for(let i=0;i<n;i++){const q=gl.getActiveUniform(pr,i);if([35678,36289,35682,35680].includes(q.type)){u.push(q.name+':'+q.type+'@'+gl.getUniform(pr,gl.getUniformLocation(pr,q.name)))}}F[u.join(' ')]=(F[u.join(' ')]||0)+1}};fr(4);return JSON.stringify(F);""")
shots([('gl',js)],'stadt',640,360)
