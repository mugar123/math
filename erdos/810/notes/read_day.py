import re,html,sys,pathlib,subprocess
for arg in sys.argv[1:]:
 f=pathlib.Path("sources/"+arg.replace("/","-")+".html")
 if not f.exists():
  subprocess.run(['curl','-fsSL','https://erdosproblemaday.com/'+('problem/' if arg.isdigit() else '')+arg,'-o',str(f)],check=True)
 s=f.read_text()
 s=re.sub('<(script|style)[^>]*>.*?</\\1>','',s,flags=re.S)
 s=re.sub('(<a [^>]+href="([^"]/[^"]+|https[^"]*)"[^>]*>)(.*?)</a>',r' \3 [\2] ',s)
 s=re.sub('<[^>]*>',' ',s)
 print('\n'.join(' '.join(t.split()) for t in html.unescape(s).splitlines() if t.strip()))
