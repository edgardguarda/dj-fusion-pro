import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"NEON":["NEON", "NEÓN", "霓虹", "ネオン", "NÉON", "NEON"],
"PÔR DO SOL":["SUNSET", "ATARDECER", "日落", "夕焼け", "COUCHER DE SOLEIL", "TRAMONTO"],
"MAR":["SEA", "MAR", "海洋", "海", "MER", "MARE"],
"ARCO-ÍRIS":["RAINBOW", "ARCOÍRIS", "彩虹", "レインボー", "ARC-EN-CIEL", "ARCOBALENO"],
"MATRIX":["MATRIX", "MATRIX", "矩阵", "マトリックス", "MATRIX", "MATRIX"],
"ROSA E AZUL":["PINK AND BLUE", "ROSA Y AZUL", "粉与蓝", "ピンクとブルー", "ROSE ET BLEU", "ROSA E BLU"],
"OURO":["GOLD", "ORO", "金色", "ゴールド", "OR", "ORO"],
"BRASA":["EMBER", "BRASA", "余烬", "燃えさし", "BRAISE", "BRACE"],
"ESCOLHER COR":["CHOOSE COLOR", "ELEGIR COLOR", "自选颜色", "色を選ぶ", "CHOISIR LA COULEUR", "SCEGLI COLORE"],
"COR DOS GRAVES":["BASS COLOR", "COLOR DE GRAVES", "低频颜色", "低音の色", "COULEUR GRAVES", "COLORE BASSI"],
"COR DOS AGUDOS":["TREBLE COLOR", "COLOR DE AGUDOS", "高频颜色", "高音の色", "COULEUR AIGUS", "COLORE ACUTI"],
"ALTURA DAS ONDAS":["WAVE HEIGHT", "ALTURA DE ONDAS", "波形高度", "波形の高さ", "HAUTEUR DES ONDES", "ALTEZZA ONDE"],
"BAIXA":["LOW", "BAJA", "低", "低", "BASSE", "BASSA"],
"ALTA":["HIGH", "ALTA", "高", "高", "HAUTE", "ALTA"],
"MÁXIMA":["MAX", "MÁXIMA", "最大", "最大", "MAXIMALE", "MASSIMA"],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
