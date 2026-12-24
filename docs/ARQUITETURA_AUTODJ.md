# Arquitetura do AUTO DJ (Edgard Guarda DJ Studio) — estado real do código

## Threads e fluxo de dados

```mermaid
flowchart LR
  subgraph ANALISE["Thread de análise (Kotlin Dispatchers.Default, prioridade baixa)"]
    DEC["Decodificador próprio<br/>file_decoder.cpp + repair.h"] --> MIR["MIR: bpm.h (grade, fase pelo bumbo)<br/>key.h (tom/Camelot)<br/>energy.h (LUFS, brilho)<br/>TrackShape.kt (estrutura, frases, drop)"]
    MIR --> NN["Beat This ONNX (grade neural, opcional)<br/>Spleeter ONNX (stems: voz, bateria, baixo, melodia)"]
    NN --> DB[("SQLite LibraryDb<br/>bpm, grade, tom, energia,<br/>LUFS, voz média, drop")]
  end
  subgraph CONTROLE["Thread de controle (AutoDj.kt, ~30 Hz)"]
    RANK["Playlist brain: AutoDj.rank<br/>tom + andamento + energia + voz + gênero"] --> PLAN["planStart / mix:<br/>saída de A e entrada de B em frase"]
    PLAN --> SM["Máquina de estados da transição<br/>MixRules.proFrame (EQ) · stemFrame (STEMS)"]
  end
  subgraph AUDIO["Thread de áudio em tempo real (C++ Oboe, sem alocação, sem trava)"]
    Q["fila SPSC de comandos"] --> ENG["engine.cpp: decks, WSOLA/vocoder,<br/>EQ 3 bandas, filtro, stems, FX,<br/>sidechain, crossfader, limitador -1 dBTP"]
  end
  DB --> RANK
  SM -- "setEq / setFilter / setStemGain / setFx / setSidechain / playSynced" --> Q
  ENG -- "posição, picos, envelope de voz" --> CONTROLE
```

## Máquina de estados da troca por stems (MixRules.stemFrame)

```mermaid
stateDiagram-v2
  [*] --> Fase1: início de frase (playSynced no "1")
  Fase1: FASE 1 · entrada rítmica\nB = só BATERIA + passa-alta ~66 Hz\nA completa
  Fase1 --> Fase2: batida da troca (início de frase)
  Fase2: FASE 2 · troca de BAIXO em 1 batida\nmelodia de B entra em 4 batidas\npassa-alta de B abre
  Fase2 --> Fase3: fim de uma frase cantada de A (vocalEntry)
  Fase3: FASE 3 · voz de A sai em 1 batida\nSÓ DEPOIS a voz de B entra\nA sai pelo crossfader, eco na cauda
  Fase3 --> [*]: B completa, A para
```

## O que a especificação pedia e o que o app faz
| Pedido | No app |
|---|---|
| C++17, áudio sem alocação/trava | Sim (testes nativos com contagem de alocação e ThreadSanitizer) |
| JUCE / Superpowered / Essentia / Rubber Band | Não: licenças GPL/AGPL/pagas. Equivalentes próprios (Oboe, WSOLA, vocoder de fase, bpm.h/key.h) |
| Grade e "1" do compasso, BPM dinâmico | Sim (bpm.h, mapa de andamento, downbeatOffset, Beat This opcional) |
| Camelot | Sim |
| Estrutura (intro/verso/refrão/drop/ponte/saída) | Sim, pela forma de onda (TrackShape.sections/structure); PONTE desde a 3.7.200 |
| Máscara de voz | Envelope da voz separada (por deck, quando os stems ficam prontos) + voz média no banco |
| LUFS e pico verdadeiro | LUFS e pico verdadeiro por faixa (banco v10); AUTO-GAIN não passa de +3 dBTP; limitador -1 dBTP no master |
| Stems em 4 faixas | Sim (Spleeter ONNX, em segundo plano; a próxima carrega uma música inteira antes) |
| Fases 1-2-3 da troca por stems | Sim (3.7.199). Em vez de loop instrumental em A, a voz de A é cortada pelo stem no fim da frase cantada: mesma garantia, sem repetir trecho |
| Sidechain | Graves (3.7.198) e presença de voz 2–4 kHz (3.7.200), nos estilos EQ/FILTRO/ECO |
| Score da próxima música | Sim (rank) |
| Echo Out / corte com andamento distante | Andamento incompatível (> 12% contando dobro/metade): ECO/FILTRO/WASH; corte só se escolhido |
