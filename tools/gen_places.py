import json, os, sys
I=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pictograms.json')))['icons']
def lit(rows): return {(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
def inner(rows,ox,oy): return {(x+ox,y+oy) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
G={ 'download':["..#..","..#..","#.#.#",".###.","..#.."],
 'documents':["#####",".....","#####",".....","###.."],
 'music':["..###","..#..","..#..","###..","###.."],
 'pictures':[".....","..#..",".#.#.","#...#","#####"],
 'videos':["#....","##...","###..","##...","#...."],
 'templates':["#####","#...#","#.#.#","#...#","#####"],
 'share':["..#..",".###.","..#..","#.#.#",".###."],
 'remote':[".###.","#.#.#","#####","#.#.#",".###."],
 'zip':[".#.#.","#.#.#",".#.#.","#.#.#",".#.#."],
 'term':["#....",".#...","#....",".....","..###"],
 'pdf':["####.","#..#.","####.","#....","#...."],
 'json':["#...#","#.#.#","#...#","#.#.#","#...#"] }
folder=lit(I['folder']); file_=lit(I['file'])
def F(g): return folder|inner(G[g],3,4)
def D(g): return file_|inner(G[g],3,5)
monitor=lit(["...........",".#########.",".#.......#.",".#.......#.",".#.......#.",".#.......#.",".#########.","....###....","...#####...","...........","..........."])
places={'folder':folder,'folder-open':folder,'inode-directory':folder,'folder-documents':F('documents'),'folder-download':F('download'),
 'folder-music':F('music'),'folder-pictures':F('pictures'),'folder-videos':F('videos'),'folder-templates':F('templates'),'folder-publicshare':F('share'),
 'folder-remote':F('remote'),'folder-recent':F('documents'),'user-home':lit(I['home']),'user-desktop':monitor,'user-trash':lit(I['trash']),
 'user-trash-full':lit(I['trash'])|{(5,5),(5,7),(4,6)}, 'folder-saved-search':folder|lit(I['search'])&{(x,y) for x in range(3,9) for y in range(4,9)}}
mimes={'text-x-generic':D('documents'),'text-plain':D('documents'),'text-markdown':D('documents'),'application-pdf':D('pdf'),'application-zip':D('zip'),
 'application-x-compressed-tar':D('zip'),'application-x-tar':D('zip'),'application-gzip':D('zip'),'application-x-archive':D('zip'),
 'audio-x-generic':D('music'),'audio-mpeg':D('music'),'image-x-generic':D('pictures'),'image-png':D('pictures'),'image-jpeg':D('pictures'),
 'video-x-generic':D('videos'),'video-mp4':D('videos'),'application-x-executable':D('term'),'application-x-shellscript':D('term'),'text-x-script':D('term'),
 'application-json':D('json'),'text-x-python':D('term'),'text-x-csrc':D('term'),'application-x-generic':file_,'unknown':file_}
def svg(l):
    P=40; off=36; d=[]
    for y in range(11):
        for x in range(11):
            on=(x,y) in l
            d.append(f'<circle cx="{off+x*P+P//2}" cy="{off+y*P+P//2}" r="{15 if on else 5}" fill="#ececec"'+('' if on else ' fill-opacity=".14"')+'/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'+''.join(d)+'</svg>\n'
root=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','icon-theme')
for sub,items in (('scalable/places',places),('scalable/mimetypes',mimes)):
    os.makedirs(os.path.join(root,sub),exist_ok=True)
    for n,l in items.items(): open(os.path.join(root,sub,n+'.svg'),'w').write(svg(l))
open(os.path.join(root,'index.theme'),'w').write('''[Icon Theme]
Name=Conduit Dot
Comment=Dot-matrix folders and file types in black and white
Inherits=Adwaita,hicolor
Directories=scalable/places,scalable/mimetypes

[scalable/places]
Size=64
MinSize=16
MaxSize=512
Type=Scalable
Context=Places

[scalable/mimetypes]
Size=64
MinSize=16
MaxSize=512
Type=Scalable
Context=MimeTypes
''')
print(len(places),len(mimes))
