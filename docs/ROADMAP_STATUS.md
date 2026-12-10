# Edgard Guarda DJ Studio — Matriz de requisitos do Roadmap Técnico

Base: 3.7.142. Este arquivo é a memória do projeto para continuar o trabalho em qualquer sessão.
Nada abaixo foi validado em aparelho físico (POCO X7 Pro, tablet, controladoras) — só o que o CI (compilação, testes unitários, E2E no emulador, teste de DSP em C++) cobre.

Classificação: **A** implementado e validado por teste automático · **B** implementado, aguardando validação física · **C** parcial · **D** experimental · **E** bloqueado · **F** não implementado (justificativa).

## Entregue nesta missão (branch `guarda-pro`)
| Item | Versão | Classe | Evidência / observação |
|---|---|---|---|
| Aprendizado de rejeição de **estilos** de transição (marca "ESSA TROCA FICOU RUIM" evita o estilo após 2 marcas, só em modo automático) | 3.7.143 | B | persiste em preferências; sem teste unitário; E2E apenas de regressão |
| 3 efeitos novos: AUTO PAN, GATE (sequenciador de gate de 16 passos), ECO DUB | 3.7.144 | A (DSP) / B (som) | `ci/fx_test.cpp`: saída finita, ganho ≤ +4 dB, pico ≤ 1,6, mix 0 = seco; testes específicos de pan, gate e cauda do dub. Qualidade sonora não medida |
| **Mix Quality Engine v1**: nota 0–100 por transição com justificativa (graves, vozes, estouro, andamento, tom, erro de alinhamento medido pelo "ouvido") | 3.7.144 | A (regras) / B (utilidade real) | `MixQualityTest`; nota registrada no diário como "QUALIDADE DA TROCA". Pesos são heurísticos, ainda não calibrados com ouvido de DJ |

## Já existente antes (preservado)
4 decks, curvas de crossfader, EQ, filtros, loops, hot cues, scratch, nudge, microfone/talkover, pré-escuta, roteamento, key-lock WSOLA, 12 FX, 16 samplers, Beat This! (ONNX), BPM clássico, tom, energia, TrackShape, Spleeter + fallback DSP, SQLite, 14 modos AUTO DJ, 16 estilos de transição, MixAdvisor, HARMONIZAR, Camelot, sincronia de fase, `listen.h`, TEMPO BLEND, anti-choque de vozes, co-piloto, diário/relatórios, mapas MIDI/aprendizado/soft takeover, jog, 7 idiomas.

## Pendências (não implementadas nesta missão)
| Requisito do roadmap | Classe | Motivo |
|---|---|---|
| Time-stretch phase vocoder / Rubber Band / Signalsmith | F | exige biblioteca externa e medição de qualidade em aparelho; WSOLA atual preservado |
| Transition Planner antecipatório / simulador de mix | C | só a nota pós-troca existe; simular antes exige modelo calibrado com dados reais de uso |
| Planejador de set (beam search) | F | depende da nota calibrada |
| Detecção de acordes / mudança de tom / swing | F | pesquisa e validação com músicas reais |
| FX por stem, stems em tempo real mais rápidos | F | exige medição de desempenho no POCO |
| Compressor de master, DC blocker, mono-bass | F | afeta o som de tudo; precisa de A/B auditivo antes de ligar |
| Gravação multipista, replay de sessão | F | escopo grande |
| MIDI clock, HID, Ableton Link, DMX | F | sem hardware para validar |
| NNAPI/QNN, perfis de desempenho, térmico | F/C | só dá para validar no aparelho |
| Fingerprint de áudio, crates inteligentes, M3U, tags de cor | F | escopo de biblioteca |

## Regras para continuar
Nova versão = novo arquivo `correcoes/<versão>.patch`; nunca force push; nunca publicar no Google Play; nunca declarar resultado de CI sem ler o log (`success` ≠ 0 falhas: procurar `RESUMO falhas=`).
