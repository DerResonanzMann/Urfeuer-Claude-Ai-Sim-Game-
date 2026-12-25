from sh import *
import sys

J=open('schlacht.js').read().replace('export function','function')
def S(a,ph,d=15,t=0):return J+f"S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.weather.rain=0;S.weather.ground=0;S.disOn=0;if(!window.WW||WW.a0!=={a}){{window.WW=schlacht(S,{a},12);WW.a0={a}}}const w=WW;let i=0;while(w.ph!=='schlacht'&&i++<60000){{S.tick(.1);S.ev.length=0}}const t0=window.T0=(window.TA==={a}?window.T0:S.t);window.TA={a};const A=w.A,B=w.B,M=()=>({{x:(A.x+B.x)/2,z:(A.z+B.z)/2}});let m=M();for(i=0;i<{t}*20;i++){{S.focus={{x:m.x,z:m.z,r:90}};S.tick(.05);m=M();cam(m.x,m.z,{d},A.rot+1.35,window.PIT||.27);const R=V.post||V.r,o=R.render;R.render=()=>{{}};V.frame(.05,1);R.render=o;S.ev.length=0}}fr(2,.001);return [w.ph,S.t-t0,w.lost]"
a=int(sys.argv[1]);shots([(f'k{a}{n}',S(a,'',d,t)) for n,d,t in [('a',17,float(sys.argv[2])),('b',10,3),('c',9,2.5)]],'modern' if a>4 else 'stadt' if a>2 else 'welt')
