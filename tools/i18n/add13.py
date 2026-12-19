import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
def crc(s): return "%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={"LIMITADOR PICO: LIGADO":["PEAK LIMITER: ON","LIMITADOR PICO: ACTIVADO","峰值限幅:开","ピークリミッター:オン","LIMITEUR CRÊTE : ACTIVÉ","LIMITATORE PICCO: ATTIVO"],
"LIMITADOR PICO: DESLIGADO":["PEAK LIMITER: OFF","LIMITADOR PICO: DESACTIVADO","峰值限幅:关","ピークリミッター:オフ","LIMITEUR CRÊTE : DÉSACTIVÉ","LIMITATORE PICCO: SPENTO"],
"Limitador de pico verdadeiro (experimental): segura os picos do master em -1 dBTP com 1,5 ms de atraso":["True-peak limiter (experimental): holds master peaks at -1 dBTP with 1.5 ms delay","Limitador de pico verdadero (experimental): sujeta los picos del master a -1 dBTP con 1,5 ms de retardo","真峰值限幅器(实验性):将主输出峰值限制在-1 dBTP,延迟1.5毫秒","トゥルーピークリミッター(実験的):マスターのピークを-1 dBTPに抑えます(遅延1.5ms)","Limiteur de crête vraie (expérimental) : maintient les crêtes du master à -1 dBTP avec 1,5 ms de latence","Limitatore di picco reale (sperimentale): tiene i picchi del master a -1 dBTP con 1,5 ms di ritardo"]}
for i,l in enumerate(langs):
    with open(f'{d}/{l}.tsv','a',encoding='utf8',newline='\n') as f:
        for k,v in T.items(): f.write(crc(k)+'\t'+v[i]+'\n')
