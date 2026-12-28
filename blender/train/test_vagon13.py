"""Cadru de probă: vagonul 13 oprit la Giurgiu, 17 iulie 2011, după-amiaza; ușa deschisă. Linia 902 nu e electrificată: fără catenară."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,random
from kit import *
import kit, wagon as W
W.D=D; W.bpy=bpy
reset(); sc=bpy.context.scene
M=W.materials()
M['lada']=simple('lada',(.115,.125,.062),(.06,.062,.033),5,.8,0,.004,(1,7,7)); M['franghie']=simple('franghie',(.42,.33,.2),(.25,.19,.11),60,.95); M['palet']=simple('palet',(.42,.31,.19),(.24,.17,.10),7,.9,0,.004,(1,8,8))
root,_=W.wagon(M,'v13',opened=float(os.environ.get('OPEN','.42')),letters=True,cargo=True)
for i in (-1,1):
    r,_=W.wagon(M,f'v{13+i}',letters=(i>0)); r.location=(i*W.LOB,0,0)
    if i<0: r.rotation_euler=(0,0,math.pi)
import scena; scena.scena(M)
cams={'larg':((14.5,-7.4,1.55),(3.4,0,1.95),30),'usa':((9.6,-5.6,1.62),(8.2,0,2.0),32),'lateral':((0,-24,2.2),(0,0,2.1),32),'aproape':((10.6,-3.2,1.85),(8.4,-.4,1.65),32)}
scena.randeaza(cams)
