import json,sys,urllib.request,urllib.parse
def get(params):
    url="https://inspirehep.net/api/literature?"+urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=60))
for a in sys.argv[1:]:
    d=get({'q':'arxiv:'+a,'fields':'control_number,titles'})
    rid=d['hits']['hits'][0]['metadata']['control_number']; ttl=d['hits']['hits'][0]['metadata']['titles'][0]['title']
    out=[];page=1
    while True:
        d=get({'q':f'refersto:recid:{rid}','size':100,'page':page,'fields':'titles,arxiv_eprints,earliest_date'})
        hs=d['hits']['hits']
        for h in hs:
            m=h['metadata'];out.append((m.get('earliest_date',''),(m.get('arxiv_eprints') or [{}])[0].get('value',''),m['titles'][0]['title']))
        if len(hs)<100: break
        page+=1
    open(f"cit_{a}.tsv",'w').write("\n".join("\t".join(x) for x in sorted(out,reverse=True)))
    print(a,rid,ttl[:60],'total',d['hits']['total'],len(out),flush=True)
