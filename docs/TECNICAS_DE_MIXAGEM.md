# Técnicas de mixagem pesquisadas (18/12/2026) e como o app as usa

Fontes (lidas em 18/12/2026; vídeos do YouTube NÃO foram assistidos: só resumos/transcrições e programas de cursos):
- Vande Veire e De Bie, EURASIP J. Audio Speech Music Process. 2018:13, "From raw audio to a seamless mix" (Drum and Bass).
- Zehren, Alunno, Bientinesi, arXiv 2007.08411, "Automatic Detection of Cue Points for DJ Mixing" (regras de DJs profissionais).
- Kim et al., arXiv 2008.10267, análise de mixagens reais de DJs.
- MixGraph, Digital DJ Pool, VibesDJ, MixScore, Dubspot, Native Instruments (via Digital DJ Pool), Pioneer DJ, DJ.Studio, Skillshare (programa do curso de Jak Bradley), Udemy (curso avançado), Crossfader.

## O que os DJs fazem (resumo)
1. **Casar andamento primeiro**, depois a FRASE: música de pista é feita em blocos de 8, 16 e 32 batidas; a que entra começa no início de uma frase.
2. **Troca de graves (bass swap):** a que entra vem com os graves cortados; no começo da frase seguinte os graves trocam num golpe só (1 a 2 batidas); nunca dois baixos juntos por mais de ~2 compassos.
3. **EURASIP:** só UMA música com graves e agudos por vez; a que entra sobe com graves e agudos abafados e eles abrem juntos no ponto da troca; depois a que sai some. Transições de 16 ou 32 compassos.
4. **Mixagens reais (Kim et al.):** o tamanho das transições se concentra em múltiplos de 32 batidas; 86% das músicas mudam o andamento menos de 5% (94,5% menos de 10%); só 2,5% mudam o tom, quase sempre 1 semitom.
5. **Escolha da técnica:** tons compatíveis e energia parecida → mistura longa (16–32 compassos); andamento igual e tom que choca → corte ou filtro; salto grande de energia → filtro ou eco; na dúvida, corte limpo no tempo 1. Eco só em troca de seção, não no pico. Não repetir a mesma técnica sempre.
6. **Ponto de entrada (Zehren):** o ponto de troca cai no tempo 1 de um período de 4 compassos, onde há novidade (ritmo, volume, timbre, harmonia) e a parte seguinte se sustenta sozinha.
7. **Conjunto (set):** curva de energia (abrir, subir, pico, descer); passos de ±1 na roda Camelot; "energy boost" de +2.
8. **Vozes:** nunca duas vozes principais juntas.

## Onde o app já faz isso
Casar andamento e fase; início em frase de 16 batidas pela saída da música (TrackShape); troca de graves em 2 batidas (EQ); filtro, eco, loop, roll, drop; vozes alternadas com stems; Camelot e curva de energia (NOITE PROFISSIONAL); entrada em ±1 semitom.

## Mudanças desta rodada
- 3.7.184: grade de 30–45% não força mais eco/fade; tom que choca em andamento casado usa filtro.
- 3.7.186: agudos trocam junto com os graves (EURASIP); início em múltiplo de 32 batidas.
- 3.7.187: drop swap no estilo EQ (o drop da que entra cai na troca dos graves).

## Ainda NÃO feito
- Escolha por estilo do som: só o brilho do timbre (3.7.188); estilo completo não.
- Escolha da próxima música pelo estilo do som.
- Nada ouvido nem medido em aparelho.

## Implementado na 3.7.190
- Estrutura por novidade espectral (frase dominante com deslocamento, drop, saída), rodízio de estilos perdoadores com grade fraca, ranking com voz/gênero/drop, troca de graves "na marcação do um". Ver docs/CONTINUIDADE.md. Ainda sem teste auditivo.
