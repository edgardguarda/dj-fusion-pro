import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"ONDE O SOM SAI":["WHERE THE SOUND GOES","DÓNDE SALE EL SONIDO","声音输出到哪里","音の出力先","OÙ SORT LE SON","DOVE ESCE IL SUONO"],
"CONTROLADORA":["CONTROLLER","CONTROLADORA","控制器","コントローラー","CONTRÔLEUR","CONTROLLER"],
"APARELHO":["DEVICE","DISPOSITIVO","设备","本体","APPAREIL","DISPOSITIVO"],
"OS DOIS":["BOTH","LOS DOS","两者","両方","LES DEUX","ENTRAMBI"],
"ENSINAR PAD MODE E PADS":["TEACH PAD MODE AND PADS","ENSEÑAR PAD MODE Y PADS","学习 PAD MODE 和打击垫","PADモードとパッドを教える","APPRENDRE PAD MODE ET PADS","INSEGNA PAD MODE E PAD"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
