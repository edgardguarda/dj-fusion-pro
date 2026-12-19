import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
def crc(s): return "%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={"MULTIBANDA: LIGADO":["MULTIBAND: ON","MULTIBANDA: ACTIVADO","多段:开","マルチバンド:オン","MULTIBANDE : ACTIVÉ","MULTIBANDA: ATTIVO"],
"MULTIBANDA: DESLIGADO":["MULTIBAND: OFF","MULTIBANDA: DESACTIVADO","多段:关","マルチバンド:オフ","MULTIBANDE : DÉSACTIVÉ","MULTIBANDA: SPENTO"],
"Multibanda (experimental): compressor suave de 3 bandas no master (grave, médio, agudo), taxa 2:1, para uniformizar a mixagem":["Multiband (experimental): gentle 3-band compressor on the master (low, mid, high), 2:1 ratio, to even out the mix","Multibanda (experimental): compresor suave de 3 bandas en el master (graves, medios, agudos), ratio 2:1, para uniformar la mezcla","多段(实验性):主输出上的柔和三段压缩器(低、中、高),压缩比2:1,使混音更均匀","マルチバンド(実験的):マスターの3バンドソフトコンプレッサー(低・中・高)、比率2:1でミックスを均一化","Multibande (expérimental) : compresseur doux 3 bandes sur le master (graves, médiums, aigus), ratio 2:1, pour uniformiser le mix","Multibanda (sperimentale): compressore morbido a 3 bande sul master (bassi, medi, alti), rapporto 2:1, per uniformare il mix"]}
for i,l in enumerate(langs):
    with open(f'{d}/{l}.tsv','a',encoding='utf8',newline='\n') as f:
        for k,v in T.items(): f.write(crc(k)+'\t'+v[i]+'\n')
