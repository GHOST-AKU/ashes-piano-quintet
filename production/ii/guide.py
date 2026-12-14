import fitz,io,os
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
out=Path('../../shared/Ash-Wood-White')
doc=fitz.open()
p=doc.new_page(width=595.276,height=841.89)
ink=(.095,.10,.119);dim=(.29,.30,.315);red=(.60,.19,.093);light=(.80,.78,.74)
items=[]
def line(y,col=light,w=.6):p.draw_line((45,y),(550,y),color=col,width=w)
def put(x,y,t,s=10,f='text',c=ink):
 items.append((x,y,t,s,f,c))
put(45,45,'V A L S E    D E S    C E N D R E S       /       I I',9,'hebo',red)
put(453,45,'排 练 与 聆 听 指 南',10,'bold',dim)
line(56,ink,1)
put(45,103,'灰烬圆舞曲',29,'title')
put(213,103,'II.',27,'tiit',red)
put(252,103,'灰 · 木 · 白',29,'title')
put(45,132,'钢琴五重奏    /    第一小提琴主奏    /    第二小提琴、中提琴、大提琴、钢琴',10,'text',dim)
put(494,132,'5 min',13,'tiit',red)
line(153)
def section(y,t,title,detail,body):
 put(45,y,t,16,'hebo',red)
 put(113,y,title,17,'title')
 put(323,y,detail,9.6,'text',dim)
 for j,r in enumerate(body):
  put(113,y+23+j*17,r,10.3,'text')
 line(y+75)
section(187,'0:00','沉重的灰','A – E    /    第 1 至 72 小节    /    总谱第 1 页',[
 '第一小提琴从 G 弦起奏，把前一乐章的 D、降 E、A、F 压入一拍。四音一弓，',
 '用弓速带出重音。第 25 小节改用长弓，把旋律拉宽。钢琴守住八分音符的速度，',
 '让弦乐下方的低音继续下沉。'])
section(295,'1:30','喧嚣的木','F – K    /    第 73 至 168 小节    /    总谱第 12 页',[
 '先听三个声部的弓杆击弦。第 105 小节，第一小提琴在按弦与空弦之间交替。',
 '第 121 小节起，三、五、七个八分音符的循环彼此错开。合奏时保持细分均匀，',
 '让各声部的重音按自己的周期穿过小节线。'])
section(403,'3:09','白色的恐怖','L – Q    /    第 169 至 264 小节    /    总谱第 27 页',[
 '第一小提琴的泛音从齐奏后的寂静中浮现。第 177 至 179 小节沿 A 弦滑过',
 '泛音点，音符提示大致轮廓。3:47 进入华彩段，4:22 冲到每分钟 228 拍。最后一记',
 '齐奏突然收住，只留钢琴与第一小提琴的高音逐渐消失。'])
put(45,516,'特殊奏法',15,'title')
rows=[('col legno battuto','用弓杆轻击弦。控制反弹，让木质起音短而清楚。'),('pizz. Bartók','将弦提离指板后释放，让弦弹回指板。圆圈上有竖划的音使用此法。'),('sul ponticello','贴近琴马拉奏，突出高次泛音。回到 ord. 时恢复通常触弦位置。'),('bariolage','在相邻琴弦间快速交替。第 105 小节起的高音 E 尽量使用空弦。'),('tremolo','符干或全音符上的三道斜划表示无量颤弓，以各自最快的可控速度换弓。'),('armonici','音符上方的小圆圈表示自然泛音，按实际发声音高记谱。')]
for i,(k,v) in enumerate(rows):
 y=546+i*27
 put(45,y,k,11.5,'tiit',red)
 put(169,y,v,9.8)
line(705)
put(45,733,'合奏准备',11,'bold')
put(113,733,'第一小提琴分谱共 11 页，连续音群间的空隙很短，建议用翻页踏板或请人协助翻谱。',10)
put(113,751,'录音采用独奏采样与移调处理。制谱软件的默认回放可能无法还原这些特殊音色。',10,'text',dim)
line(780,ink,1)
put(45,800,'PIANO QUINTET     /     II',8.5,'hebo',dim)
put(370,800,'录音时间以本乐章的 MP3 为准',9,'text',dim)
fonts={'text':'SansCJK-Regular','bold':'SansCJK-Bold','title':'SerifCJK-Bold'}
for f,fn in fonts.items():
 font=TTFont('/usr/share/fonts/opentype/noto/Noto'+fn+'.ttc',fontNumber=2)
 opts=subset.Options();opts.layout_features=[];opts.retain_gids=True
 sb=subset.Subsetter(options=opts);sb.populate(text=''.join(q[2] for q in items if q[4]==f))
 sb.subset(font)
 buf=io.BytesIO();font.save(buf)
 p.insert_font(fontname=f,fontbuffer=buf.getvalue())
for x,y,t,s,f,c in items:p.insert_text((x,y),t,fontsize=s,fontname=f,color=c)
doc.set_metadata({'title':'灰烬圆舞曲 II · 排练与聆听指南'})
doc.save(out/'Guide.pdf',garbage=4,deflate=True)
q=fitz.open(out/'Guide.pdf')
q[0].get_pixmap(matrix=fitz.Matrix(1.48,1.48)).save('proof/Guide.png')
