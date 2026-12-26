import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"TOCADO":["ELAPSED","TRANSCURRIDO","已播放","経過","ÉCOULÉ","TRASCORSO"],
"RESTANTE":["REMAINING","RESTANTE","剩余","残り","RESTANT","RIMASTO"],
"TOTAL":["TOTAL","TOTAL","总长","全長","TOTAL","TOTALE"],
"FIM ÀS":["ENDS AT","TERMINA A LAS","结束于","終了時刻","FIN À","FINE ALLE"],
"COMPASSO":["BAR","COMPÁS","小节","小節","MESURE","BATTUTA"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
