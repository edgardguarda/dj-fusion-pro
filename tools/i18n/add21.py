import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"ENSAIAR NO FONE":["PREVIEW IN HEADPHONES","ENSAYAR EN AURICULARES","耳机试听","ヘッドホンで試聴","ÉCOUTER AU CASQUE","PROVA IN CUFFIA"],
"ENSAIANDO NO FONE":["PREVIEWING IN HEADPHONES","ENSAYANDO EN AURICULARES","耳机试听中","ヘッドホンで試聴中","ÉCOUTE AU CASQUE","PROVA IN CUFFIA…"],
"ENVIAR AO SOM":["SEND TO MAIN OUT","ENVIAR AL SONIDO","发送到主输出","メインへ送る","ENVOYER AU SON","INVIA ALL'AUDIO"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
