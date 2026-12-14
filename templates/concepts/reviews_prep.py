from PIL import Image, ImageFilter
A='/mnt/user-data/attachments/7406e2e2-bf3b-58e8-820d-36563167680d/'
K=1320/1186
# (file, scale, crop(y0,y1) in displayed coords, blur boxes in displayed coords)
HS=(122,98,448,182); HL=(242,160,655,290)
J=[('6daa67b0-image.jpg',1,(92,1445),[HS,(148,525,712,778),(280,1375,460,1428)]),
('8beb34d3-image.jpg',1,(92,1445),[HS,(280,1392,460,1443)]),
('6d92e33d-image.jpg',1,(92,1445),[HS,(280,1022,460,1073)]),
('c486fa2e-image.jpg',1,(92,1445),[HS]),
('955e44d3-image.png',K,(150,2352),[HL,(42,512,952,834),(335,1845,1135,1925),(432,410,758,482),(440,2322,745,2352)]),
('9711ca65-image.png',K,(150,2352),[HL]),
('ebb192d8-image.png',K,(150,2352),[HL,(585,1372,1135,1448),(585,1745,1135,1820),(432,868,756,940),(440,2310,745,2352)]),
('ca589902-image.png',K,(150,2352),[HL,(240,312,1135,665)]),
('1b31b0fb-image.png',K,(150,2352),[HL]),
('89da5628-image.png',K,(150,2352),[HL,(45,680,950,1592)])]
for i,(f,k,(y0,y1),boxes) in enumerate(J,1):
    im=Image.open(A+f).convert('RGB'); w,h=im.size
    for (a,b,c,d) in boxes:
        box=(int(a*k),int(b*k),int(c*k),int(d*k)); reg=im.crop(box)
        small=reg.resize((max(1,reg.size[0]//15),max(1,reg.size[1]//15)),Image.BILINEAR).resize(reg.size,Image.BILINEAR).filter(ImageFilter.GaussianBlur(int(14*k)))
        im.paste(small,box)
    cr=im.crop((0,int(y0*k),w,int(y1*k))); cr.save(f'c{i}.png'); print(i,cr.size)
ims=[Image.open(f'c{i}.png') for i in range(1,11)]
sh=Image.new('RGB',(5*330,2*620),'#555')
for k,im in enumerate(ims):
    t=im.copy(); t.thumbnail((320,600)); sh.paste(t,((k%5)*330+5,(k//5)*620+5))
sh.save('crops.png')
