import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"ROXO PROFUNDO":["DEEP PURPLE","MORADO PROFUNDO","深紫","ディープパープル","VIOLET PROFOND","VIOLA PROFONDO"],
"OCEANO":["OCEAN","OCÉANO","海洋","オーシャン","OCÉAN","OCEANO"],
"CARVÃO E LIMA":["CHARCOAL AND LIME","CARBÓN Y LIMA","炭黑与青柠","チャコール&ライム","CHARBON ET LIME","CARBONE E LIME"],
"PERSONALIZADA":["CUSTOM","PERSONALIZADA","自定义","カスタム","PERSONNALISÉE","PERSONALIZZATA"],
"PERSONALIZADA: escolha você mesmo a cor de cada deck, o tom do fundo e se o fundo é claro ou escuro.":["CUSTOM: choose the color of each deck, the background tone and whether the background is light or dark.","PERSONALIZADA: elige el color de cada deck, el tono del fondo y si el fondo es claro u oscuro.","自定义:自选每个唱机的颜色、背景色调以及浅色或深色背景。","カスタム:各デッキの色、背景の色合い、明るい/暗い背景を自分で選べます。","PERSONNALISÉE : choisissez la couleur de chaque platine, la teinte du fond et s'il est clair ou sombre.","PERSONALIZZATA: scegli il colore di ogni deck, la tonalità dello sfondo e se lo sfondo è chiaro o scuro."],
"COR DO DECK A":["DECK A COLOR","COLOR DEL DECK A","A机颜色","デッキAの色","COULEUR PLATINE A","COLORE DECK A"],
"COR DO DECK B":["DECK B COLOR","COLOR DEL DECK B","B机颜色","デッキBの色","COULEUR PLATINE B","COLORE DECK B"],
"TOM DO FUNDO":["BACKGROUND TONE","TONO DEL FONDO","背景色调","背景の色合い","TEINTE DU FOND","TONALITÀ SFONDO"],
"FUNDO ESCURO":["DARK BACKGROUND","FONDO OSCURO","深色背景","暗い背景","FOND SOMBRE","SFONDO SCURO"],
"FUNDO CLARO":["LIGHT BACKGROUND","FONDO CLARO","浅色背景","明るい背景","FOND CLAIR","SFONDO CHIARO"],
"Skin personalizada com fundo escuro":["Custom skin with dark background","Skin personalizada con fondo oscuro","深色背景的自定义皮肤","暗い背景のカスタムスキン","Skin personnalisée à fond sombre","Skin personalizzata con sfondo scuro"],
"Skin personalizada com fundo claro":["Custom skin with light background","Skin personalizada con fondo claro","浅色背景的自定义皮肤","明るい背景のカスタムスキン","Skin personnalisée à fond clair","Skin personalizzata con sfondo chiaro"],
"Tom + BPM":["Key + BPM","Tono + BPM","调性+BPM","キー+BPM","Tonalité + BPM","Tonalità + BPM"],
"Importação":["Import order","Orden de importación","导入顺序","取り込み順","Ordre d'import","Ordine di importazione"],
"AUTO: TOM+BPM ✓":["AUTO: KEY+BPM ✓","AUTO: TONO+BPM ✓","自动:调性+BPM ✓","自動:キー+BPM ✓","AUTO : TONALITÉ+BPM ✓","AUTO: TONALITÀ+BPM ✓"],
"AUTO: MANTER ORDEM":["AUTO: KEEP ORDER","AUTO: MANTENER ORDEN","自动:保持顺序","自動:順序を保つ","AUTO : GARDER L'ORDRE","AUTO: MANTIENI ORDINE"],
"Ao importar músicas: ligado ordena por tom (Camelot) e BPM; desligado mantém a ordem em que entraram":["When importing: on sorts by key (Camelot) and BPM; off keeps the order they came in","Al importar: activado ordena por tono (Camelot) y BPM; desactivado mantiene el orden de entrada","导入时:开启按调性(Camelot)和BPM排序;关闭则保持导入顺序","取り込み時:オンでキー(Camelot)とBPM順、オフで取り込み順を保つ","À l'import : activé trie par tonalité (Camelot) et BPM ; désactivé garde l'ordre d'arrivée","All'importazione: attivo ordina per tonalità (Camelot) e BPM; disattivo mantiene l'ordine di arrivo"],
"Importação: ordena por tom (Camelot) e BPM.":["Import: sorts by key (Camelot) and BPM.","Importación: ordena por tono (Camelot) y BPM.","导入:按调性(Camelot)和BPM排序。","取り込み:キー(Camelot)とBPM順に並べます。","Import : trie par tonalité (Camelot) et BPM.","Importazione: ordina per tonalità (Camelot) e BPM."],
"Importação: mantém a ordem em que as músicas entraram.":["Import: keeps the order the songs came in.","Importación: mantiene el orden en que entraron las canciones.","导入:保持歌曲导入的顺序。","取り込み:曲を取り込んだ順に保ちます。","Import : garde l'ordre d'arrivée des morceaux.","Importazione: mantiene l'ordine in cui sono entrati i brani."],
"ordenadas por tom (Camelot) e BPM":["sorted by key (Camelot) and BPM","ordenadas por tono (Camelot) y BPM","已按调性(Camelot)和BPM排序","キー(Camelot)とBPM順に整列","triées par tonalité (Camelot) et BPM","ordinate per tonalità (Camelot) e BPM"],
"na ordem de importação":["in import order","en orden de importación","按导入顺序","取り込み順","dans l'ordre d'import","in ordine di importazione"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
