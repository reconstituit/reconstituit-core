"""python shorts/coperta_simpla.py imagine.png out.jpg TEXT y : copertă 1080x1920, un singur titlu roșu"""
import sys,cv2,cairo,numpy as np
W,H=1080,1920; im=cv2.imread(sys.argv[1]); h,w=im.shape[:2]; k=max(W/w,H/h); im=cv2.resize(im,(round(w*k),round(h*k)),interpolation=cv2.INTER_LANCZOS4); x=(im.shape[1]-W)//2; y0=(im.shape[0]-H)//2; im=im[y0:y0+H,x:x+W]
im=cv2.LUT(im,np.array([255*(i/255)**.82 for i in range(256)]).round().astype(np.uint8))
b=np.zeros((H,W,4),np.uint8); b[...,:3]=im; b[...,3]=255; s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.select_font_face("Anton"); c.set_font_size(230); y=float(sys.argv[4])
for t in sys.argv[3].split("|"):   # „|” = rând nou
    c.set_font_size(230); z=min(190 if "|" in sys.argv[3] else 250,230*960/c.text_extents(t).x_advance); c.set_font_size(z); c.move_to(W/2-c.text_extents(t).x_advance/2,y); c.text_path(t); c.set_line_join(1); c.set_source_rgb(0,0,0); c.set_line_width(z*.13); c.stroke_preserve(); c.set_source_rgb(1,.16,.12); c.fill(); y+=z*1.25
s.flush(); cv2.imwrite(sys.argv[2],b[...,:3],[1,94])
