# Edgard Guarda DJ Studio — Matriz de requisitos do Roadmap (guarda-pro)

Este arquivo é a memória do projeto: a próxima sessão continua daqui. **Nada foi testado em aparelho físico** (POCO X7 Pro, tablet, controladoras). O que consta como validado foi validado por compilação, testes unitários, testes de DSP no computador/CI (normal, AddressSanitizer+UBSan, ThreadSanitizer) e E2E no emulador.

Classes: **A** implementado e validado computacionalmente · **B** implementado e compilado, aguardando validação física · **C** experimental com fallback seguro · **D** parcial (o que falta está na nota) · **E** bloqueado por impedimento técnico demonstrável · **F** não implementado.

Regra de honestidade: módulo testado mas **não ligado** ao motor/AUTO DJ não conta como integrado; a integração é uma linha separada.

## Totais

- Requisitos listados: **78**
- A — Implementado e validado computacionalmente: **52**
- B — Implementado, compilado e aguardando validação física: **8**
- C — Experimental, com fallback seguro: **4**
- D — Parcialmente implementado: **10**
- E — Bloqueado por impedimento técnico demonstrável: **0**
- F — Não implementado: **4**
- Implementação (A+B+C, sem contar parciais como concluídos): **82%**; parciais (D): 13%; não implementados (F): 5%
- Validação computacional (A): **67%**
- Bloqueios (E): nenhum demonstrado. O que ficou como F foi por escopo/tempo ou por exigir mexer no callback de áudio em tempo real sem poder ouvir o resultado; cada linha diz o motivo.

## Testes (evidência real do GitHub Actions; resultados mais recentes: run 48783343653, versão 3.7.149, branch guarda-pro — 0 falhas no emulador, JUnit 78/0, laboratório DSP 216582/216574/216574 com 0 falhas; SYNC corrigido na 3.7.148)

Tabela da primeira avaliação (run 48668265327, versão 3.7.145):

| Suíte | Resultado |
|---|---|
| Compilação do app (NDK + Kotlin + R8) | OK (inclui a ponte JNI do planejador) |
| JUnit 4 (testes unitários) | 78 testes, 0 falhas |
| Efeitos de deck (fx_test, 16 efeitos) | 49 verificações, 0 falhas |
| Laboratório de DSP — normal (-O2) | 216.565 verificações, 0 falhas |
| Laboratório de DSP — AddressSanitizer + UBSan | 216.558 verificações, 0 falhas |
| Laboratório de DSP — ThreadSanitizer | 216.558 verificações, 0 falhas |
| E2E no emulador Android (123 passos) | 121 OK, **2 reprovados**: SYNC travado (correção de fase) e CENSURA — os dois são testes de tempo que oscilam no emulador lento do GitHub (já apareciam em execuções anteriores da base 3.7.142, que teve 5 reprovações em conjuntos diferentes); a CENSURA continua precisando de confirmação no aparelho |
| Desempenho (x tempo real, CI) | vocoder de fase 65x · mixer de 4 stems 110x · simulador de transição 366x · limitador de pico verdadeiro 243x · multibanda 259x · estrutura 1306x · motor headless de 4 decks 14x |

### Run 48674832054, versão 3.7.146 (planejador de set, passos E2E novos, análise estática)

| Suíte | Resultado |
|---|---|
| Compilação | OK |
| JUnit 4 | 78 testes, 0 falhas |
| Efeitos de deck | 49 verificações, 0 falhas |
| Laboratório de DSP normal / ASan+UBSan / TSan | 216.582 / 216.574 / 216.574 verificações, 0 falhas |
| Análise estática clang -Werror | OK |
| E2E no emulador | 124 OK, 2 reprovados (SYNC travado e CENSURA, testes de tempo que oscilam no emulador) |
| Passo PLANEJADOR (JNI) | OK: 3 alternativas em 1480 ms no emulador (lento, 2 CPUs) |
| Passo ORDENAR MIXAGEM | OK: 6 músicas, nenhuma perdida |


## Requisitos


### Time stretching / pitch

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Vocoder de fase (módulo offline, pvstretch.h) | A | duração ±0,2%, tom ±5 cents (110/440/1760 Hz × 5 razões), sem estalos, nível ±0,04 |
| Travamento de fase por picos (phase locking) | A | coerência harmônica medida; tom do sinal harmônico ±5 cents |
| Fase estéreo coerente | A | correlação E/D e balanço preservados (teste) |
| Pitch shifting aprimorado (módulo) | A | ±8 cents em -5/+3/+7 semitons, duração igual |
| Preservação de transientes (reinício de fase) | D | implementado e MEDIDO: piorou o pré-eco (0,29 vs 0,17); fica desligado por padrão. Falta um método melhor (posicionamento de quadros em ataques) |
| Latência e custo do vocoder medidos | A | latência 1536 amostras (32 ms a 48 kHz); ~50x tempo real no CI |
| Vocoder de fase em fluxo (pvstream.h): hop a hop, sem alocar, compensação de latência pela posição do deck | A | tom ±5 cents (3 frequências × 3 taxas), nível ±0,04, sem estalos, taxa variável sem buracos, reinício completo na hora, fora da faixa sem NaN; alinhamento de bumbo 60 Hz até 11,3 ms (resolução da medição ≈ 1 ciclo); 18x tempo real com 4 decks no CI |
| Vocoder em fluxo ligado ao motor (botão VOCODER, desligado por padrão, só com key-lock e sem troca de tom; fallback WSOLA) | C | teste do motor real (Engine) com e sem vocoder, troca no meio, ASan+UBSan; o som só se valida ouvindo no aparelho |
| Signalsmith Stretch / Rubber Band (avaliar e integrar) | F | não avaliado nesta sessão: sem acesso de rede para baixar e checar licença/código; alternativa própria entregue |

### Stems

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Mixer de 4 stems: ganho, mute, solo | A | soma neutra exata; mute/solo conferidos contra a referência |
| EQ por stem (3 bandas) | A | −24 dB nos graves mede > 12 dB de queda; isolamento verificado |
| Filtro por stem (DJ) | A | passa-baixa a fundo derruba > 20 dB os agudos |
| Efeitos por stem com wet/dry (DeckFx real) | A | wet 0 = seco exato (<1e-5); wet 0,9 muda o som |
| Roteamento por stem (master / fone) | A | baixo no fone sai do master e entra no fone |
| Automação por stem (linhas de pontos) | A | rampa de ganho sem estalo |
| Isolamento: mexer num stem não altera os outros | A | 8 alterações × 4 stems × 3 vizinhos, saída idêntica bit a bit |
| Entrada inválida (NaN/inf) não contamina | A | saída sempre finita |
| Ligar o mixer de stems/FX por stem ao motor em tempo real | F | exige alterar o callback de áudio; fora do que dá para validar sem aparelho |

### Dinâmica

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Limitador de pico verdadeiro com lookahead (módulo) | A | teto −1 dBTP respeitado (±0,3 dB), sem NaN, sem estalos novos, ganho 1 abaixo do teto; latência 1,5 ms |
| Volume integrado LUFS (BS.1770, portão duplo) | A | referência −20,0 LUFS exata a 48 kHz |
| Auto headroom (ganho para o alvo sem passar o teto) | A | leva −20 a −14 LUFS respeitando o teto de pico verdadeiro |
| Compressor multibanda 3 bandas (LR4) | A | resposta plana ±0,3 dB; redução 4:1 dos graves ±1,2 dB; agudos intactos |
| Limitador de pico verdadeiro ligado ao master do motor (botão LIMITADOR PICO, desligado por padrão) | C | 3.7.147: experimental; desligar volta ao caminho antigo sem alteração; som a validar no aparelho |
| Compressor multibanda ligado ao master do motor (botão MULTIBANDA, desligado por padrão, antes do limitador) | C | implementado e compilado; o algoritmo é testado no laboratório, mas o efeito no motor ao vivo só se valida ouvindo no aparelho |
| Ligar auto headroom ao motor | F | não feito: depende de medir a faixa antes de tocar |

### Análise musical

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Estrutura musical por seções (módulo structure.h) | D | fronteiras exatas e classificação certa em música sintética; falta validar em músicas reais e ligar ao AUTO DJ (que usa TrackShape) |
| Detecção de frases (16 batidas) | D | grade de frases e fronteiras alinhadas; sem detecção de frase 'irregular' |
| Análise harmônica por trecho | D | usa key.h por seção; confiável em acordes limpos, instável com percussão (documentado no teste) |
| Beatgrid dinâmico (andamento variável) | B | já existia (tempoSections); não alterado |
| Pontos ideais de entrada/saída (sugestão) | D | mixInSec/mixOutSec do structure.h testados em sintético; não ligados ao AUTO DJ |
| Atividade vocal por trecho | D | medida de conflito vocal por banda; sem detector dedicado de voz |

### Simulação e planejamento

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Simulador antecipado / renderizador offline (mixsim.h) | A | 6 técnicas, determinístico, duração exata, WAVs de referência gerados no CI |
| Geração e avaliação de alternativas + escolha da melhor | A | ordem total=nota+preferência; reavaliar a melhor dá a mesma nota |
| Planejador ligado ao AUTO DJ (JNI, flag desligada por padrão) | C | experimental: aparece no diário (PLANEJADOR…), só decide no automático com nota ≥70 e par compatível; validação física pendente |
| Previsão x resultado real no diário (calibração) | B | diário registra 'o simulador tinha previsto N' ao lado da nota medida |

### Mix Quality Engine

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Nota por transição no app (Kotlin) com justificativa | A | MixQualityTest (JUnit) + diário QUALIDADE DA TROCA |
| Métrica: desalinhamento rítmico | A | mede 0/25/60/−40 ms com erro < 8 ms |
| Métrica: conflito de graves | A | janelado; troca de graves < fade |
| Métrica: conflito vocal/médios | A | janelado; troca de stems < fade |
| Métrica: conflito harmônico | A | distância no círculo das quintas × sobreposição |
| Métrica: cancelamento de fase | A | inversão de fase = 0,95+ |
| Métrica: mascaramento espectral | A | 6 bandas ponderadas por energia, janelado |
| Métrica: clipping | A | contagem de amostras > 0,999 |
| Métrica: saltos de volume | A | 18 dB medido ±2 |
| Métrica: silêncio involuntário | A | 1,0 s medido ±0,1 |
| Métrica: perda de energia | A | queda de 20 dB medida > 15 |
| Métrica: artefatos/estalos | A | descontinuidade detectada; fontes com ataques secos descontadas |
| Pesos heurísticos documentados e configuráveis | A | struct MixWeights; zerar pesos anula a penalidade (teste) |
| Calibração dos pesos com avaliação humana | D | estrutura existe (pesos separados); falta coletar notas de DJs |

### Aprendizado e automação

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Aprendizado de rejeição de pares | B | já existia |
| Aprendizado de rejeição de estilos de transição | B | 3.7.143: persistido, evita estilo após 2 marcas; E2E de regressão no CI |
| Preference Learning Engine completo (skips, duração, horário) | F | não implementado |
| Automation Timeline Engine (motor) | D | linhas de automação por stem; sem timeline global nem editor |
| Editor de transições: prévia simulada com o áudio real dos dois decks, alternativas com nota e botão USAR gravando no par (somado ao editor de duração/estilo por par já existente) | B | implementado e compilado; a nota é previsão por medidas, não audição; sem editor de curvas/automação por tempo |
| Planejador de set: ordem da fila por busca em feixe (setplan.h) | A | recupera a cadeia ideal (custo 35,9 = ideal), nunca pior que o guloso, primeira faixa fixa, 200 faixas em 0,02 s |
| Planejador de set ligado ao botão ORDENAR MIXAGEM (JNI, fallback guloso antigo) | B | 3.7.146; passo E2E confere que a ordenação mantém todas as músicas; validação com sua biblioteca pendente |
| Set Intelligence completo (arco de energia automático, lacunas da biblioteca) | D | arco de energia implementado no algoritmo (testado), não exposto na interface |

### Infraestrutura de testes sem celular

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Audio Engine Test Harness (ci/dsp_lab_test.cpp) | A | executa no computador e no CI com o mesmo código do app |
| Headless Audio Engine (HeadlessRig, 4 decks) | A | MIDI simulado, crossfader, volumes, sem NaN |
| Offline Audio Renderer + WAVs de referência | A | WAVs publicados em e2e-resultado.zip |
| Gerador de sinais sintéticos, batidas/grades, estéreo, stems | A | dsp_lab.h |
| Simulador de eventos MIDI | A | notas, CC de volume/crossfader/filtro |
| Simulador de automações | A | linhas de automação + eventos no tempo |
| Simulador de transições automáticas | A | mixsim.h + planejador |
| Testes de regressão sonora | A | notas de referência por técnica ±3 e ordem relativa |
| Benchmarks de processamento | A | linhas BENCH no relatório (x tempo real) |
| Testes de integridade de buffers | A | canários nas bordas, blocos de 0/1/63/64/65/1000 |
| Testes de concorrência | A | SPSC 200 mil itens em ordem; 4 decks em threads = sequencial; TSan |
| Testes de estabilidade | A | 30 s de FX com troca aleatória; sem NaN |
| CENSURA feita dentro do motor de áudio (tempo em quadros de áudio, volta exata, cancela com seek/prato/pausa) | A | teste do motor real: desvio 0,0 ms em 3 velocidades × 3 posições com blocos irregulares; 10 censuras seguidas sem acumular erro; normal, ASan+UBSan e TSan. Substitui a versão com relógio do app e 3 comandos, que falhou em parte das rodadas do emulador |
| Testes de recuperação | A | vocoder após entrada ruim; NaN na entrada do stem mixer |
| AddressSanitizer + UBSan no CI | A | passo próprio no e2e.sh |
| ThreadSanitizer no CI | A | passo próprio no e2e.sh |
| Análise estática (clang -Wall -Wextra -Werror) | A | passo de CI na 3.7.146: módulos de DSP e testes sem avisos |

### Diagnóstico

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Diagnóstico profissional: aparelho, memória, temperatura | B | linha APARELHO no relatório (núcleos, memória, heap, nativo, status térmico) |
| Tempo de inferência/modelos de IA no relatório | D | já há stems/IA no relatório; sem tempos por inferência |

### Já existiam e foram preservados

| Requisito | Classe | Evidência / o que falta |
|---|---|---|
| Slip, Quantize, Beat Jump, Slicer, Loop Roll, Sequenciador, Sampler, Gravação, Exportação, Biblioteca, Waveforms | B | existem no app; não foram alterados nesta missão |
| 3 efeitos novos: AUTO PAN, GATE, ECO DUB | A | fx_test: finitos, ganho ≤ +4 dB, mix 0 = seco, testes específicos; som a ouvir no aparelho |

## Como continuar

1. Ler o último run em guarda-pro (`gh run list`); `success` não significa zero falhas: procurar `RESUMO falhas=` e `FALHA` no log do job.
2. Prioridades que dependem só de código: (a) [feito na 3.7.150: vocoder em fluxo com chave experimental e fallback WSOLA]; (b) ligar o mixer de stems/FX por stem ao callback; (c) ligar o limitador de pico verdadeiro como opção; (d) usar structure.h no AUTO DJ como segunda opinião; (e) coletar notas de DJs para calibrar `MixWeights`.
3. Prioridades que dependem do aparelho: ouvir os WAVs de `e2e-resultado.zip/audio`, comparar a nota do simulador com a nota medida no diário (`o simulador tinha previsto N`), validar CENSURA, SYNC e os três efeitos novos.
4. Regras: novo `correcoes/<versão>.patch` a cada versão; nunca force push; nunca publicar no Google Play; nunca commitar arquivos de assinatura/segredos.
