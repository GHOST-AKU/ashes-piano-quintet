# p through f, one digit per stave (the piano has one common line)
def expressive(bars):
 dnames='ppp pp p mp mf f ff fff'.split()
 def head(n,j):
  return next((x for x in bars[n][j] if x.pitches),None)
 def dynamics(n,letters):
  for j,c in enumerate(letters):
   if c=='-':continue
   x=head(n,j)
   if x and not x.dyn:x.dyn=dnames[int(c)]
 for n,v in {
   9:'53334',13:'4--33',16:'5--4-',17:'54444',20:'65555',21:'66556',24:'54444',25:'42123',29:'53233',33:'64434',37:'54334',40:'65555',
   41:'43433',45:'54344',49:'53333',53:'64444',56:'66655',57:'64455',61:'55555',65:'66556',70:'76666',71:'77777',72:'6--65',
   73:'-333-',75:'5----',76:'----2',77:'44443',81:'32222',85:'54444',88:'5---5',89:'54544',93:'43334',97:'54444',101:'65555',
   105:'41223',109:'53233',113:'43333',117:'54444',119:'66555',120:'6---6',121:'43333',125:'54444',129:'43334',133:'65555',
   137:'32222',141:'43333',145:'54444',149:'65545',153:'64454',157:'55555',161:'65555',165:'76666',168:'77777',
   169:'0----',170:'----1',171:'-0---',173:'1-1--',175:'---1-',177:'31111',180:'1222-',181:'32222',183:'54444',184:'55555',
   185:'32111',186:'----2',189:'43333',193:'54444',197:'65555',200:'66666',201:'5----',204:'---43',205:'411-2',207:'5----',208:'2--22',
   209:'3----',211:'6----',212:'---54',213:'64344',216:'66665',217:'54444',221:'65555',225:'53344',229:'65555',232:'77777',
   233:'54455',237:'65556',241:'54444',245:'65555',249:'66666',253:'76666',256:'77777',257:'64444',259:'55555',261:'77777',262:'0---0',264:'0---0'}.items():dynamics(n,v)
 for a,b,v in [(13,17,'034'),(17,20,'01234'),(24,25,'03'),(25,29,'01234'),(29,33,'01234'),(37,40,'01234'),(41,45,'01'),(49,53,'01234'),(61,65,'01234'),(65,70,'023'),(81,85,'01234'),(97,101,'01234'),(105,109,'012'),(113,117,'01234'),(129,133,'014'),(137,141,'01'),(145,149,'0124'),(161,165,'01234'),(173,177,'0'),(181,183,'01234'),(185,189,'0123'),(193,197,'0123'),(205,207,'0'),(209,211,'0'),(213,216,'0123'),(225,229,'01234'),(241,245,'01234'),(249,253,'0'),(257,259,'1234'),(259,261,'01234')]:
  for j in map(int,v):
   x,y=head(a,j),head(b,j)
   if x and y and x.dyn and y.dyn and x.dyn!=y.dyn:
    x.hair='<' if dnames.index(x.dyn)<dnames.index(y.dyn) else '>'
 for j,words in enumerate([
 {9:'con moto',25:'molto espressivo',41:'agitato',57:'marcato',65:'sul pont.',75:'ord., secco',89:'spiccato',105:'bariolage',113:'ordinario',121:'saltando',137:'ironico',145:'ord.',153:'feroce',161:'sul pont.',169:'flautando',177:'gliss. armonici sul La, ad lib.',180:'ord.',181:'sul pont.',185:'ord.',201:'solo',205:'dolce',209:'bariolage',213:'ord.',217:'quasi gridando',233:'sul G e D' if False else 'brillante',257:'sul pont.',262:'flautando'},
 {3:'',5:'sul pont.',9:'ord.',25:'sul tasto',41:'ord.',73:'col legno batt.',89:'arco',105:'sul pont.',121:'col legno batt.',137:'arco',169:'',171:'flautando',177:'sul pont.',185:'ord.',213:'sul pont.',217:'ord.',233:'col legno batt.',241:'arco',257:'sul pont.'},
 {9:'détaché',25:'sul tasto',41:'ord.',73:'col legno batt.',89:'pizz.',105:'arco',121:'col legno batt.',137:'arco',153:'col legno batt.',169:'',173:'sul pont.',185:'ord.',213:'sul pont.',217:'ord.',233:'col legno batt.',241:'arco',257:'sul pont.'},
 {9:'pesante',49:'sul pont.',57:'ord.',73:'col legno batt.',89:'pizz. Bartók',105:'arco',121:'col legno batt.',137:'pizz.',153:'arco',161:'pizz. Bartók',175:'arco, senza vibr.',185:'ord.',204:'pizz. Bartók',213:'arco',233:'pizz. Bartók',241:'arco'},
 {9:'poco ped.',25:'legato',41:'senza ped.',57:'marcato',76:'secco',121:'meccanico',137:'leggiero',170:'una corda, con ped.',197:'tre corde',217:'senza ped.',257:'con pedale',262:'lasciar vibrare'}]):
  for n,w in words.items():
   if not w:continue
   x=head(n,j)
   if x is None: x=bars[n][j][0]
   x.expr=w
