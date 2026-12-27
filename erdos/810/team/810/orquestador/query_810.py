import urllib.request, urllib.parse, xml.etree.ElementTree as ET, sys, pathlib
query=sys.argv[1]
path=pathlib.Path('sources')/(sys.argv[2]+'.xml')
if not path.exists():
 url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=query,max_results=30))
 print(url,flush=True)
 path.write_bytes(urllib.request.urlopen(url,timeout=30).read())
root=ET.fromstring(path.read_text()); ns='{http://www.w3.org/2005/Atom}'
for i in root.iter(ns+'entry'):
 print(i.findtext(ns+'id'),i.findtext(ns+'title'),i.findtext(ns+'summary')[:300])
