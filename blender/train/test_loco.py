"""Cadre de probă: LOCO=da (Giurgiu, fără fire) sau LOCO=ea (Brașov, cu catenară)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
from kit import *
import wagon as W, loco as L, scena
W.D=D; W.bpy=bpy; reset(); M=L.mats(W.materials()); w=os.environ.get('LOCO','da')
M['lada']=M['franghie']=M['palet']=M['wood']
half=8.5 if w=='da' else 9.9; (L.da if w=='da' else L.ea)(M)
for i in range(2): r,_=W.wagon(M,f'v{i+1}'); r.location=(-half-W.LOB/2-i*W.LOB,0,0)
scena.scena(M,w=='ea')
f=1 if w=='da' else 1.13
cams={'larg':((half+7.5,-7.2,1.6),(half-6.6,.2,2.35 if w=='da' else 2.7),32),'lateral':((0,-19*f,2.1),(0,0,2.35 if w=='da' else 2.9),32),'fata':((half+4.6,-2.6,1.75),(half-1.2,-.1,2.3),32)}
scena.randeaza(cams)
