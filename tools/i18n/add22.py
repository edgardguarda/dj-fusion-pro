import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"LINEAR":["LINEAR","LINEAL","线性","リニア","LINÉAIRE","LINEARE"],
"RÁPIDA":["FAST","RÁPIDA","快速","高速","RAPIDE","VELOCE"],
"AVISOS IMPORTANTES":["IMPORTANT NOTICES","AVISOS IMPORTANTES","重要声明","重要なお知らせ","AVIS IMPORTANTS","AVVISI IMPORTANTI"],
"ESCONDER OS AVISOS":["HIDE NOTICES","OCULTAR AVISOS","隐藏声明","お知らせを隠す","MASQUER LES AVIS","NASCONDI GLI AVVISI"],
"LER TODOS OS AVISOS":["READ ALL NOTICES","LEER TODOS LOS AVISOS","阅读全部声明","お知らせをすべて読む","LIRE TOUS LES AVIS","LEGGI TUTTI GLI AVVISI"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
