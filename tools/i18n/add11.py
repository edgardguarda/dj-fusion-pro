import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
def crc(s): return "%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={"AUTO PAN":["AUTO PAN","AUTO PAN","自动声像","オートパン","AUTO PAN","AUTO PAN"],
"GATE":["GATE","GATE","门限","ゲート","GATE","GATE"],
"ECO DUB":["DUB ECHO","ECO DUB","回声(Dub)","ダブエコー","ÉCHO DUB","ECO DUB"]}
for i,l in enumerate(langs):
    with open(f'{d}/{l}.tsv','a',encoding='utf8',newline='\n') as f:
        for k,v in T.items(): f.write(crc(k)+'\t'+v[i]+'\n')
