import urllib.parse as u,urllib.request as req,sys,re,xml.etree.ElementTree as ET, pathlib
s=' '.join(sys.argv[1:])
q=s if ':' in s else f'all:"{s}"'
data={'search_query':q,'sortBy':'submittedDate','sortOrder':'descending','max_results':35}
file=pathlib.Path('sources/arxiv-'+re.sub('[^0-9A-Za-z]','_',s)+'.txt')
if not file.exists():
 r=req.urlopen('https://export.arxiv.org/api/query?'+u.urlencode(data),timeout=45)
 file.write_bytes(r.read())
root=ET.fromstring(file.read_bytes())
def get(n,k):return ' '.join(n.find('{*}'+k).text.split())
print(get(root,'totalResults'))
for n in root.findall('{*}entry'):
 print(get(n,'id').split('/abs/')[-1],get(n,'title'),', '.join(get(a,'name') for a in n.findall('{*}author'))[:180]); print(get(n,'summary')[:1000])
