import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"MEIA-NOITE":["MIDNIGHT", "MEDIANOCHE", "午夜", "ミッドナイト", "MINUIT", "MEZZANOTTE"],
"NEON ROSA E CIANO":["NEON PINK AND CYAN", "NEÓN ROSA Y CIAN", "霓虹粉与青", "ネオンピンクとシアン", "NÉON ROSE ET CYAN", "NEON ROSA E CIANO"],
"CEREJA E MENTA":["CHERRY AND MINT", "CEREZA Y MENTA", "樱桃与薄荷", "チェリーとミント", "CERISE ET MENTHE", "CILIEGIA E MENTA"],
"DESERTO":["DESERT", "DESIERTO", "沙漠", "砂漠", "DÉSERT", "DESERTO"],
"FLORESTA":["FOREST", "BOSQUE", "森林", "フォレスト", "FORÊT", "FORESTA"],
"COBRE E AÇO":["COPPER AND STEEL", "COBRE Y ACERO", "铜与钢", "銅とスチール", "CUIVRE ET ACIER", "RAME E ACCIAIO"],
"LILÁS E LIMÃO":["LILAC AND LIME", "LILA Y LIMA", "丁香与青柠", "ライラックとライム", "LILAS ET CITRON", "LILLA E LIME"],
"GELO NEON":["NEON ICE", "HIELO NEÓN", "霓虹冰", "ネオンアイス", "GLACE NÉON", "GHIACCIO NEON"],
"CORAL E TURQUESA":["CORAL AND TURQUOISE", "CORAL Y TURQUESA", "珊瑚与青绿", "コーラルとターコイズ", "CORAIL ET TURQUOISE", "CORALLO E TURCHESE"],
"AREIA":["SAND", "ARENA", "沙色", "サンド", "SABLE", "SABBIA"],
"MENTA CLARA":["LIGHT MINT", "MENTA CLARA", "浅薄荷", "ライトミント", "MENTHE CLAIRE", "MENTA CHIARA"],
"ROSA CLARO":["LIGHT PINK", "ROSA CLARO", "浅粉", "ライトピンク", "ROSE CLAIR", "ROSA CHIARO"],
"CIANO ELÉTRICO":["ELECTRIC CYAN", "CIAN ELÉCTRICO", "电光青", "エレクトリックシアン", "CYAN ÉLECTRIQUE", "CIANO ELETTRICO"],
"VINHO E OURO":["WINE AND GOLD", "VINO Y ORO", "酒红与金", "ワインとゴールド", "VIN ET OR", "VINO E ORO"],
"OLED PRETO":["OLED BLACK", "NEGRO OLED", "OLED 纯黑", "OLEDブラック", "NOIR OLED", "NERO OLED"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
