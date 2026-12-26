import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
def crc(s): return "%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"BRANCO E CINZA":["WHITE AND GRAY","BLANCO Y GRIS","白与灰","ホワイト&グレー","BLANC ET GRIS","BIANCO E GRIGIO"],
"BRANCO E GELO":["WHITE AND ICE","BLANCO Y HIELO","白与冰蓝","ホワイト&アイス","BLANC ET GLACE","BIANCO E GHIACCIO"],
"VERDE E AMARELO":["GREEN AND YELLOW","VERDE Y AMARILLO","绿与黄","グリーン&イエロー","VERT ET JAUNE","VERDE E GIALLO"],
"PRETO E OURO":["BLACK AND GOLD","NEGRO Y ORO","黑与金","ブラック&ゴールド","NOIR ET OR","NERO E ORO"],
"AZUL NOITE":["NIGHT BLUE","AZUL NOCHE","夜蓝","ナイトブルー","BLEU NUIT","BLU NOTTE"],
"VERMELHO E CINZA":["RED AND GRAY","ROJO Y GRIS","红与灰","レッド&グレー","ROUGE ET GRIS","ROSSO E GRIGIO"],
"A  VOLTAR AO TEXTO NORMAL":["A  BACK TO NORMAL TEXT","A  VOLVER AL TEXTO NORMAL","A  恢复正常文字","A  通常の文字に戻す","A  RETOUR AU TEXTE NORMAL","A  TORNA AL TESTO NORMALE"],
"Voltar ao texto de tamanho normal":["Back to normal text size","Volver al tamaño de texto normal","恢复正常文字大小","通常の文字サイズに戻す","Revenir à la taille de texte normale","Torna alla dimensione normale del testo"],
"VOLTAR AO TEXTO NORMAL (sai do modo palco)":["BACK TO NORMAL TEXT (leaves stage mode)","VOLVER AL TEXTO NORMAL (sale del modo escenario)","恢复正常文字(退出舞台模式)","通常の文字に戻す(ステージモード終了)","RETOUR AU TEXTE NORMAL (quitte le mode scène)","TORNA AL TESTO NORMALE (esce dalla modalità palco)"],
"Texto 30% maior (o total nunca passa de 1,5 vezes o normal)":["Text 30% larger (the total never exceeds 1.5 times normal)","Texto 30% mayor (el total nunca pasa de 1,5 veces lo normal)","文字大30%(总大小不超过正常的1.5倍)","文字30%拡大(合計は通常の1.5倍まで)","Texte 30 % plus grand (le total ne dépasse jamais 1,5 fois la normale)","Testo più grande del 30% (il totale non supera mai 1,5 volte il normale)"],
"✕ FECHAR":["✕ CLOSE","✕ CERRAR","✕ 关闭","✕ 閉じる","✕ FERMER","✕ CHIUDI"],
"NAVEGAR":["NAVIGATE","NAVEGAR","浏览","ナビゲート","NAVIGUER","NAVIGA"],
"ANDAMENTO":["TEMPO","TEMPO","速度","テンポ","TEMPO","TEMPO"],
"arraste a onda: move a GRADE":["drag the wave: moves the GRID","arrastra la onda: mueve la REJILLA","拖动波形:移动网格","波形をドラッグ:グリッドを動かす","faites glisser l'onde : déplace la GRILLE","trascina l'onda: sposta la GRIGLIA"],
"arraste a onda: procura na MÚSICA":["drag the wave: seeks in the TRACK","arrastra la onda: busca en la CANCIÓN","拖动波形:在曲目中定位","波形をドラッグ:曲内をシーク","faites glisser l'onde : cherche dans le MORCEAU","trascina l'onda: cerca nel BRANO"],
"CONFIGURAÇÃO RECOMENDADA":["RECOMMENDED SETTINGS","CONFIGURACIÓN RECOMENDADA","推荐设置","おすすめ設定","RÉGLAGES RECOMMANDÉS","IMPOSTAZIONI CONSIGLIATE"],
"APLICAR CONFIGURAÇÃO RECOMENDADA":["APPLY RECOMMENDED SETTINGS","APLICAR CONFIGURACIÓN RECOMENDADA","应用推荐设置","おすすめ設定を適用","APPLIQUER LES RÉGLAGES RECOMMANDÉS","APPLICA LE IMPOSTAZIONI CONSIGLIATE"],
"Aplicar a configuração recomendada do AUTO DJ":["Apply the recommended AUTO DJ settings","Aplicar la configuración recomendada del AUTO DJ","应用AUTO DJ推荐设置","AUTO DJのおすすめ設定を適用","Appliquer les réglages recommandés de l'AUTO DJ","Applica le impostazioni consigliate dell'AUTO DJ"],
"Põe o AUTO DJ no melhor ajuste conhecido: estilo e duração automáticos, tom, co-piloto, mistura de andamento, anti-choque, PLANEJADOR e LIMITADOR DE PICO ligados. MULTIBANDA e VOCODER ficam desligados (mudam o timbre; ligue se gostar).":["Puts AUTO DJ in the best known setup: automatic style and length, key matching, co-pilot, tempo blend, anti-clash, PLANNER and PEAK LIMITER on. MULTIBAND and VOCODER stay off (they change the timbre; turn them on if you like them).","Pone el AUTO DJ en el mejor ajuste conocido: estilo y duración automáticos, tono, copiloto, mezcla de tempo, anti-choque, PLANIFICADOR y LIMITADOR DE PICO activados. MULTIBANDA y VOCODER quedan apagados (cambian el timbre; actívalos si te gustan).","将AUTO DJ设为已知最佳配置:自动风格与时长、调性匹配、副驾驶、速度渐变、防冲突,并开启规划器和峰值限制器。多段和声码器保持关闭(会改变音色,喜欢再开)。","AUTO DJを最適な設定にします:スタイルと長さは自動、キー調整、コパイロット、テンポブレンド、衝突回避、プランナーとピークリミッターをオン。マルチバンドとボコーダーはオフのまま(音色が変わるので好みでオン)。","Met l'AUTO DJ dans le meilleur réglage connu : style et durée automatiques, tonalité, copilote, fondu de tempo, anti-conflit, PLANIFICATEUR et LIMITEUR DE CRÊTE activés. MULTIBANDE et VOCODEUR restent désactivés (ils changent le timbre ; activez-les si vous aimez).","Imposta l'AUTO DJ sulla migliore configurazione nota: stile e durata automatici, tonalità, copilota, fusione del tempo, anti-scontro, PIANIFICATORE e LIMITATORE DI PICCO attivi. MULTIBANDA e VOCODER restano spenti (cambiano il timbro; attivali se ti piacciono)."],
}
for i,l in enumerate(langs):
    with open(f'{d}/{l}.tsv','a',encoding='utf8',newline='\n') as f:
        for k,v in T.items(): f.write(crc(k)+'\t'+v[i]+'\n')
