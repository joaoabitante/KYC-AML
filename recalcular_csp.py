from pathlib import Path
import base64,hashlib,re,json
path=Path('vercel.json')
config=json.loads(path.read_text(encoding='utf8'))
csp=config['headers'][0]['headers'][0]
for tag in ('style','script'):
 hashes=set()
 for f in Path('.').glob('*.html'):
  for content in re.findall('<'+tag+r'\b[^>]*>(.*?)</'+tag+'>',f.read_text('utf8'),re.S):
   hashes.add("'sha256-"+base64.b64encode(hashlib.sha256(content.encode()).digest()).decode()+"'")
 csp['value']=re.sub(tag+r'-src [^;]+;',tag+'-src '+' '.join(sorted(hashes))+';',csp['value'])
path.write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf8')