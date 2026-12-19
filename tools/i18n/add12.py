import zlib
langs=['en','es','zh','ja','fr','it']
d='/tmp/s112/app/src/main/assets/i18n'
def crc(s): return "%08x"%(zlib.crc32(s.encode('utf8'))&0xffffffff)
T={
"PLANEJADOR: LIGADO":["PLANNER: ON","PLANIFICADOR: ACTIVADO","规划器:开","プランナー:オン","PLANIFICATEUR : ACTIVÉ","PIANIFICATORE: ATTIVO"],
"PLANEJADOR: DESLIGADO":["PLANNER: OFF","PLANIFICADOR: DESACTIVADO","规划器:关","プランナー:オフ","PLANIFICATEUR : DÉSACTIVÉ","PIANIFICATORE: SPENTO"],
"Planejador (experimental): simula as trocas possíveis com o áudio real antes de cada mixagem e escolhe a de maior nota (só no modo automático)":[
 "Planner (experimental): simulates the possible transitions with the real audio before each mix and picks the highest-scoring one (automatic mode only)",
 "Planificador (experimental): simula las transiciones posibles con el audio real antes de cada mezcla y elige la de mayor nota (solo en modo automático)",
 "规划器(实验性):每次混音前用真实音频模拟可行的过渡,并选择得分最高的(仅自动模式)",
 "プランナー(実験的):各ミックスの前に実際の音声で可能なトランジションをシミュレーションし、最高点のものを選びます(自動モードのみ)",
 "Planificateur (expérimental) : simule les transitions possibles avec l'audio réel avant chaque mix et choisit la mieux notée (mode automatique uniquement)",
 "Pianificatore (sperimentale): simula le transizioni possibili con l'audio reale prima di ogni mix e sceglie quella con il voto più alto (solo modo automatico)"],
}
for i,l in enumerate(langs):
    with open(f'{d}/{l}.tsv','a',encoding='utf8',newline='\n') as f:
        for k,v in T.items(): f.write(crc(k)+'\t'+v[i]+'\n')
