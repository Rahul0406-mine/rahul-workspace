"""Index of every extracted part: signature, what was taken, from which picture, licence, what it suits. Also makes the small previews for the page."""
import json,os,glob,cv2,numpy as np
from art import TX,TX1,R,find,strips,cover,tile,thr,res
W='https://commons.wikimedia.org/wiki/File:'; PV=R+'v2/previews/'; os.makedirs(PV,exist_ok=True)
PD='Public domain'
S=dict(
 gesture=('A child held in a storm cap, red chalk study','Rembrandt van Rijn',W+'Rembrandt.fallhut.jpg',PD),
 note=('US five dollar note, series 2003A','Bureau of Engraving and Printing',W+'US_$5_series_2003A_obverse.jpg',PD),
 mosaic=('Mosaics of Justinian and Theodora, San Vitale, Ravenna','photos by Petar Milosevic',W+'Theodora_mosaic_-_Basilica_San_Vitale_(Ravenna).jpg','CC BY-SA 4.0'),
 goya=('The Sleep of Reason Produces Monsters','Francisco de Goya',W+'Francisco_Jos%C3%A9_de_Goya_y_Lucientes_-_The_sleep_of_reason_produces_monsters_(No._43),_from_Los_Caprichos_-_Google_Art_Project.jpg',PD),
 goya2=('Of What Ill Will He Die?','Francisco de Goya',W+'Capricho_40,_Of_what_ill_will_he_die,_by_Francisco_de_Goya_y_Lucientes,_1797-1798,_etching_and_aquatint_-_Museum_Berggruen_-_DSC03777.JPG',PD),
 signac=('The Port of Saint-Tropez','Paul Signac',W+'Paul_Signac_-_The_Port_of_Saint-Tropez_-_Google_Art_Project.jpg',PD),
 acrylic=('Abstract landscape with sun','Fons Heijnsbroek',W+"'Abstract_landscape_with_sun'_-_large_acrylic_painting_on_canvas,_painted_in_1990_by_Dutch_artist_Fons_Heijnsbroek,_free_image_of_art_in_high_resolutions.jpg",'CC0'),
 rinpa=('Wind God and Thunder God screens','Tawaraya Sotatsu',W+'Fujinraijin-tawaraya.jpg',PD),
 adam=('The Creation of Adam','Michelangelo',W+'Michelangelo_-_Creation_of_Adam_(cropped).jpg',PD),
 girl=('Girl with a Pearl Earring','Johannes Vermeer',W+'1665_Girl_with_a_Pearl_Earring.jpg',PD),
 redon=('The Eye, Like a Strange Balloon','Odilon Redon',W+'To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg',PD),
 fuji=('Red Fuji','Katsushika Hokusai',W+'Red_Fuji_southern_wind_clear_morning.jpg',PD),
 plate=('Ming plate, Jingdezhen kilns','photo by PHGCOM',W+'Ming_plate_15th_century_Jingdezhen_kilns_Jiangxi.jpg',PD),
 vitruvius=('Vitruvian Man','Leonardo da Vinci',W+'Da_Vinci_Vitruve_Luc_Viatour.jpg',PD),
 cup=('Cup repaired with kintsugi','Chiara Lorenzetti',W+'TazzaKintsugiChiaraarte.jpg','CC BY-SA 4.0'),
 klimt=('Portrait of Adele Bloch-Bauer I','Gustav Klimt',W+'Gustav_Klimt_046.jpg',PD))
E=dict(
 chalk=dict(style='Red chalk (gesture drawing)',signature='One dusty red line that skips over the paper grain, pressed hard in the middle and soft at the ends.',parts=dict(line='3 real strokes, straightened, bent along any path',surface='tan paper with fibres',color='one red, one paper'),src='gesture',method='extracted',files=['chalk_0.png','chalk_paper_tile.png']),
 engrave=dict(style='Engraving',signature='Thin parallel lines that swell in the shadows and cross in the darkest parts. No grey anywhere.',parts=dict(line='gap 2 to 3 picture pixels, weight by tone',tone='wider lines, then crossed lines',color='green black ink, cream paper'),src='note',method='measured, then drawn',files=[]),
 mono=dict(style='Monoline line art',signature='One line of the same width everywhere, round ends, no fill.',parts=dict(line='one fixed width'),src=None,method='drawn',files=[]),
 mosaic=dict(style='Mosaic',signature='Small near-square tiles in rows that follow the shape, light mortar gaps, every tile a slightly different color.',parts=dict(shape='482 single gold tiles, cut out one by one and laid in new rows',color='gold, sea blue, earth red'),src='mosaic',method='extracted',files=['tesserae']),
 aqua=dict(style='Etching with aquatint',signature='Grainy tone in a few hard steps, bare paper for light, scratchy lines on top in the dark.',parts=dict(tone='the grain, as a map of where ink sits at each darkness',line='hatching gap measured from a second Goya print'),src='goya',src2='goya2',method='extracted grain, measured lines',files=['goya_grain_tile.png','goya_grain_thr.npy','goya_hatch_tile.png']),
 signac=dict(style='Pointillism (Signac)',signature='Short separate dabs of pure color that mix only in your eye.',parts=dict(surface='evening light dabs as a repeating tile',color='violet, orange, aqua, cream'),src='signac',method='extracted',files=['../../textures/signac_water_tile.png','../../textures/signac_tile.png']),
 acrylic=dict(style='Acrylic',signature='One pull of a flat brush: solid color, bristle streaks, rough ends.',parts=dict(line='3 real brush pulls with their streaks'),src='acrylic',method='extracted',files=['acrylic_0.png','acrylic_1.png','acrylic_2.png']),
 leaf=dict(style='Japanese gold leaf (Rinpa)',signature='Flat gold with faint square seams and small worn spots.',parts=dict(surface='gold leaf squares as a repeating tile'),src='rinpa',method='extracted, gold made deeper',files=['rinpa_leaf_tile.png']),
 doodle=dict(style='Whiteboard doodle',signature='Fat marker, wobbly shapes, fast zigzag fill, two or three colors.',parts=dict(line='marker width and wobble'),src=None,method='drawn',files=[]),
 fresco=dict(style='Renaissance and fresco',signature='Pale plaster with a few long thin cracks, brown ink, roman capitals, gold only on what matters.',parts=dict(surface='plaster tile, plus its real cracks as a separate mask',color='plaster, umber, gold'),src='adam',method='extracted',files=['fresco_plaster_tile.png','fresco_cracks.png']),
 oil=dict(style='Vermeer, cracked old oil',signature='A fine net of cracks where each crack stops at an older one, over smooth dark paint.',parts=dict(surface='the crack net alone, as a mask, and the cracked dark ground',color='pearl, blue, ochre, near black'),src='girl',method='extracted',files=['vermeer_net_tile.png','vermeer_dark_tile.png']),
 stipple=dict(style='Stipple portrait hedcut',signature='Only black dots in rows that follow the form. Bigger dots make shadow.',parts=dict(tone='dot size by darkness'),src=None,method='drawn',files=[]),
 dark=dict(style='Scratchboard',signature='White lines scratched out of black.',parts=dict(surface='black crayon ground from a Redon print',line='white lines that follow the form'),src='redon',method='extracted ground, drawn lines',files=['../../textures/redon_dark_tile.png','../../textures/redon_sky_thr.npy']),
 print=dict(style='Ukiyo-e woodblock',signature='Flat ink with a dark fade at one edge, a thin dark outline that sits slightly off, soft paper.',parts=dict(surface='printed ink surface as a tile',color='Red Fuji red and blue'),src='fuji',method='extracted ink, measured fade',files=['print_red_tile.png']),
 porcelain=dict(style='Blue and white porcelain',signature='One blue on white glaze, darker where the brush leaves a pool at the edge.',parts=dict(color='glaze white and cobalt from the plate',line='darker edges, drawn'),src='plate',method='measured, then drawn',files=[]),
 leonardo=dict(style='Leonardo notebooks',signature='Thin brown pen on warm speckled paper, shading in one slanted direction, notes in the margin.',parts=dict(surface='the paper as a tile',color='brown inks',line='one-way hatching, drawn'),src='vitruvius',method='extracted paper, drawn lines',files=['leonardo_paper_tile.png']),
 seam=dict(style='Kintsugi',signature='An uneven gold ridge that joins broken dark pieces.',parts=dict(line='a real gold seam, straightened, bent along any path',color='dark glaze, gold'),src='cup',method='extracted',files=['seam_0.png']))
def sq(im,s=320):
    h,w=im.shape[:2]; k=min(h,w); im=im[(h-k)//2:(h+k)//2,(w-k)//2:(w+k)//2]; return cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA if k>s else cv2.INTER_LINEAR)
A='/home/claude/rahul-workspace/Work/content-creation/style-library/images/art/'
def pic(f,x,y,w,h): return cv2.imread(A+f)[y:y+h,x:x+w]
def onpaper(p,bg,s=320):
    q=cv2.imread(p,-1).astype(np.float32); h,w=q.shape[:2]; k=s*.92/min(w,h*6); q=cv2.resize(q[:, :min(w,h*6)],None,fx=k,fy=k); out=np.full((s,s,3),bg,np.float32); hh,ww=min(q.shape[0],s),min(q.shape[1],s); y,x=(s-hh)//2,(s-ww)//2; a=q[:hh,:ww,3:]/255; out[y:y+hh,x:x+ww]=out[y:y+hh,x:x+ww]*(1-a)+q[:hh,:ww,:3]*a; return out.astype(np.uint8)
def t(n,k=420): p=find(n+'_tile.png'); return sq(cv2.imread(p)[:k,:k])
def grid(n): 
    F=sorted(glob.glob(TX+'tesserae/*.png'))[:49]; return np.vstack([np.hstack([cv2.copyMakeBorder(cv2.imread(F[r*7+c]),3,3,3,3,cv2.BORDER_CONSTANT,value=(235,235,235)) for c in range(7)]) for r in range(7)])
if __name__=='__main__':
    P=dict(chalk=(pic('gesture-drawing-real-1.jpg',150,300,200,200),onpaper(TX+'chalk_0.png',245)),engrave=(pic('engraving-2.jpg',500,110,70,70),None),mosaic=(pic('mosaic-real-2.jpg',330,760,420,420),sq(grid(0))),aqua=(pic('etching-aquatint-real-1.jpg',300,800,300,300),cv2.cvtColor((255*(thr('goya_grain')[:420,:420]>.5)).astype(np.uint8),cv2.COLOR_GRAY2BGR)),signac=(pic('pointillism-2.jpg',330,460,120,110),t('signac_water',160)),acrylic=(pic('acrylic-real-1.jpg',1420,580,560,560),onpaper(TX+'acrylic_0.png',245)),leaf=(pic('rinpa-gold-screen-real-2.jpg',1010,60,240,240),t('rinpa_leaf')),fresco=(pic('fresco-real-1.jpg',1230,60,640,640),255-cv2.imread(TX+'fresco_cracks.png')),oil=(pic('vermeer-real-2.jpg',1610,1900,370,370),255-t('vermeer_net')),dark=(pic('surrealism-2.jpg',420,714,80,80),t('redon_dark',220)),print=(pic('hokusai-real-1.jpg',1130,560,360,360),t('print_red')),porcelain=(pic('blue-white-porcelain-real-1.jpg',860,560,240,240),None),leonardo=(pic('leonardo-notebooks-real-1.jpg',1290,1010,150,150),t('leonardo_paper')),seam=(pic('kintsugi-real-1.jpg',1120,960,440,440),onpaper(TX+'seam_0.png',30)))
    for k,(a,b) in P.items():
        cv2.imwrite(PV+k+'-source.jpg',sq(a),[1,86]); 
        if b is not None: cv2.imwrite(PV+k+'-part.jpg',sq(b),[1,86])
    out=[]
    for k,e in E.items():
        s=S.get(e['src'] or ''); d=dict(id=k,**{a:b for a,b in e.items() if a not in('src','src2')}); 
        if s: d.update(source_picture=s[0],artist=s[1],link=s[2],license=s[3])
        if e.get('src2'): q=S[e['src2']]; d['second_picture']=dict(title=q[0],artist=q[1],link=q[2],license=q[3])
        out.append(d)
    json.dump(out,open(R+'v2/index.json','w'),indent=1,ensure_ascii=False); print(len(out))
