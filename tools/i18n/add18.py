import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
crc=lambda s:"%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"STEMS":["STEMS","STEMS","分轨","ステム","STEMS","STEMS"],
"APARÊNCIA":["LOOK","APARIENCIA","外观","外観","APPARENCE","ASPETTO"],
"PERFIS":["PROFILES","PERFILES","配置方案","プロファイル","PROFILS","PROFILI"],
"Separar voz e instrumentos (IA) e como usar":["Split vocals and instruments (AI) and how to use them","Separar voz e instrumentos (IA) y cómo usarlos","人声与乐器分离(AI)及使用方式","ボーカルと楽器の分離(AI)と使い方","Séparer voix et instruments (IA) et les utiliser","Separare voce e strumenti (IA) e come usarli"],
"Skins, cores personalizadas e cores das ondas":["Skins, custom colors and wave colors","Skins, colores personalizados y colores de las ondas","皮肤、自定义颜色和波形颜色","スキン、カスタムカラー、波形の色","Skins, couleurs personnalisées et couleurs des ondes","Skin, colori personalizzati e colori delle onde"],
"Tom, tempo, modo em pé, texto e toque":["Key, tempo, portrait mode, text and touch","Tono, tempo, modo vertical, texto y toque","调性、速度、竖屏模式、文字与触控","キー、テンポ、縦画面、文字とタッチ","Tonalité, tempo, mode portrait, texte et toucher","Tonalità, tempo, modo verticale, testo e tocco"],
"Salvar configurações e macros de um toque":["Save settings and one-touch macros","Guardar configuraciones y macros de un toque","保存配置与一键宏","設定の保存とワンタッチマクロ","Enregistrer les réglages et macros en un toucher","Salva impostazioni e macro a un tocco"],
"SUGESTÕES ✓":["SUGGESTIONS ✓","SUGERENCIAS ✓","推荐 ✓","おすすめ ✓","SUGGESTIONS ✓","SUGGERIMENTI ✓"],
"SUGESTÕES":["SUGGESTIONS","SUGERENCIAS","推荐","おすすめ","SUGGESTIONS","SUGGERIMENTI"],
"Mostrar ou esconder a lista de próximas músicas sugeridas para o deck parado":["Show or hide the list of suggested next songs for the stopped deck","Mostrar u ocultar la lista de próximas canciones sugeridas para el deck parado","显示或隐藏停止唱机的推荐下一首列表","停止中のデッキの次の曲の提案リストを表示/非表示","Afficher ou masquer la liste des prochains morceaux suggérés pour la platine arrêtée","Mostra o nascondi i brani consigliati per il deck fermo"],
"LIMPAR TUDO":["CLEAR ALL","LIMPIAR TODO","全部清除","すべて消去","TOUT EFFACER","CANCELLA TUTTO"],
"Apagar todas as músicas da biblioteca de uma vez (pede confirmação; não apaga os arquivos do celular)":["Remove all songs from the library at once (asks to confirm; does not delete files on the phone)","Quitar todas las canciones de la biblioteca de una vez (pide confirmación; no borra los archivos del móvil)","一次清除资料库中的所有歌曲(需确认;不会删除手机上的文件)","ライブラリの全曲を一度に削除(確認あり。スマホのファイルは消えません)","Retirer tous les morceaux de la bibliothèque d'un coup (demande confirmation ; ne supprime pas les fichiers du téléphone)","Rimuovi tutti i brani dalla libreria in una volta (chiede conferma; non cancella i file del telefono)"],
"Tirar TODAS as músicas da biblioteca? Os arquivos no celular não são apagados.":["Remove ALL songs from the library? Files on the phone are not deleted.","¿Quitar TODAS las canciones de la biblioteca? Los archivos del móvil no se borran.","清除资料库中的所有歌曲?手机上的文件不会被删除。","ライブラリの全曲を削除しますか?スマホのファイルは消えません。","Retirer TOUS les morceaux de la bibliothèque ? Les fichiers du téléphone ne sont pas supprimés.","Rimuovere TUTTI i brani dalla libreria? I file sul telefono non vengono cancellati."],
"SIM, LIMPAR TUDO":["YES, CLEAR ALL","SÍ, LIMPIAR TODO","是,全部清除","はい、すべて消去","OUI, TOUT EFFACER","SÌ, CANCELLA TUTTO"],
"Confirmar: apagar todas as músicas da biblioteca":["Confirm: remove all songs from the library","Confirmar: quitar todas las canciones de la biblioteca","确认:清除资料库中所有歌曲","確認:ライブラリの全曲を削除","Confirmer : retirer tous les morceaux de la bibliothèque","Conferma: rimuovi tutti i brani dalla libreria"],
"Cancelar: não apagar nada":["Cancel: delete nothing","Cancelar: no borrar nada","取消:不删除任何内容","キャンセル:何も削除しない","Annuler : ne rien supprimer","Annulla: non cancellare nulla"],
"MODO ATUAL: ":["CURRENT MODE: ","MODO ACTUAL: ","当前模式:","現在のモード:","MODE ACTUEL : ","MODALITÀ ATTUALE: "],
}
for i,l in enumerate(langs):
    p=f'{d}/{l}.tsv'
    have={x.split('\t')[0] for x in open(p,encoding='utf8')}
    with open(p,'a',encoding='utf8',newline='\n') as f:
        for k,v in T.items():
            if crc(k) not in have: f.write(crc(k)+'\t'+v[i]+'\n')
