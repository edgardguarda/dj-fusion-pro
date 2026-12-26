# Continuidade (passagem de bastão entre sessões)

Última versão no código: **3.7.153** (aguardando CI; a 3.7.152 passou no CI e foi entregue) (branch `guarda-pro`). Última versão com CI verde e APK entregue ao dono: **3.7.150**.
**3.7.151 tem um bug (app fechava ao abrir)**; a 3.7.152 corrige, mas **ainda não passou por CI** (o GitHub recusou iniciar por falha de cobrança da conta antiga). Primeira tarefa em qualquer sessão nova: rodar o CI da 3.7.152 e conferir `RESUMO falhas=`, ausência de `FATAL EXCEPTION` e de `FALHA APK FINAL`, e que a CENSURA passou (`censura 1` / `censura 2` no relatório).

## Como o projeto é montado (importante)
- `projeto.zip` = base (3.7.97 ou similar) + `correcoes/*.patch` aplicados em ordem (`sort -V`, `patch -p1 -N`). A versão do app vem do nome do último patch. Para reconstruir a árvore de trabalho: `unzip projeto.zip` numa pasta vazia e aplicar os patches em ordem.
- Novo patch = `python3 tools/mkpatch.py <arvore_antiga> <arvore_nova> correcoes/3.7.NNN.patch` (valide aplicando numa cópia da árvore antiga e `diff -rq` contra a nova).
- Workflow `.github/workflows/e2e.yml` dispara em push que mude `projeto.zip`, `correcoes/**` ou `icones/**` (e manualmente). Docs/ferramentas/CLAUDE.md não disparam. ~40 min por rodada. Compila, roda JUnit, testes nativos (`ci/e2e.sh`: efeitos, laboratório DSP normal/ASan+UBSan/TSan, motor+vocoder, motor+censura, clang), emulador E2E (`E2ETest.kt`) e publica o release `e2e-ultimo` (APK `EdgardGuardaDJStudio.apk`, `relatorio.txt`, etc.).
- "success" do workflow ≠ zero falhas: ler o log do job e procurar `RESUMO falhas=`, `FALHA`, `^e:`, `FATAL EXCEPTION`.
- Não dar push com um run em andamento. Não há Android SDK local: só o CI compila o Kotlin. O C++ do núcleo compila localmente com g++/clang++ (`engine.cpp` e os testes de `ci/`).
- **Armadilha já vista:** propriedades do `AppViewModel` lidas pelo `startPolling()` (que roda no construtor) devem ser declaradas ANTES dos blocos `init` (ver `censorAt`, `bigErrSince`).
- Traduções: chave de runtime = CRC32 do texto pt em UTF-8 (`%08x`), em `assets/i18n/<idioma>.tsv` (`chave<TAB>tradução`). Exemplos de scripts em `tools/i18n/`.
- `assinatura-edgard.p12` + senha em `build.gradle.kts` estão no repositório: **nunca tornar o repositório público**; recomendar ao dono trocar a assinatura antes da Play Store.

## O que foi feito nesta frente (3.7.143–3.7.152)
Novos módulos C++ em `app/src/main/cpp/core/`: `dsp_lab.h`, `mixmetrics.h`, `stemfx.h`, `pvstretch.h` (vocoder offline), `pvstream.h` (vocoder em fluxo), `mixsim.h`, `headless.h`, `plan_bridge.h`, `dynamics.h`, `structure.h`, `setplan.h`. No motor: limitador de pico verdadeiro (botão LIMITADOR PICO), compressor multibanda (MULTIBANDA), vocoder de fase (VOCODER, só com key-lock), CENSURA feita dentro do motor (`Engine::censor`, comando `Censor`, bit 4 do estado do deck). Kotlin: planejador de transição (PLANEJADOR), editor de transição com prévia simulada, ordenação de set por busca em feixe, aprendizado de estilos ruins, SYNC travado com reajuste de posição (3.7.148). Todos os recursos experimentais vêm DESLIGADOS por padrão.
Estado detalhado e contagens A–F: `docs/ROADMAP_STATUS.md`.

## Pendências (em ordem de risco crescente)
1. Validar 3.7.152 no CI e entregar o APK.
2. Ganho automático (auto headroom) no motor; análise de estrutura (`structure.h`) no AUTO DJ.
3. Mixer de stems com efeitos por stem no callback do motor (`stemfx.h`).
4. Editor de curvas/automação por tempo; aprendizado de preferências completo; biblioteca inteligente.
5. Calibrar `MixWeights` com notas humanas; avaliar Signalsmith/Rubber Band (precisa de rede).
Validação física (só o dono): ouvir limitador/multibanda/vocoder, conferir alinhamento de batida, CENSURA e SYNC nas controladoras.

## Observações do dono
Pediu rapidez e economia de plano; prefere uma rodada por item, cada recurso novo desligado por padrão; quer o APK só depois de o CI confirmar build e testes.


## 3.7.153 (lote de 12/12/2026)
Texto grande/modo palco (escala total limitada a 1,5×, barra de abas rolável, chip fixo "VOLTAR AO TEXTO NORMAL" e botão em Ajustes), 10 skins (claras: BRANCO E CINZA, BRANCO E GELO; novas: VERDE E AMARELO, PRETO E OURO, AZUL NOITE, VERMELHO E CINZA), editor da grade redesenhado, LED do SYNC acende com sync travado ou deck mestre, botão APLICAR CONFIGURAÇÃO RECOMENDADA no AUTO DJ (planejador e limitador de pico agora ligados por padrão em instalações novas), passo novo no E2E (texto grande + todas as skins).
**Nada disso foi visto em aparelho.** Conferir no CI: `RESUMO falhas=`, o passo "TEXTO GRANDE e SKINS". Contraste das skins claras e o LED do SYNC dependem do dono olhar no POCO/controladora.

## 3.7.156
ONDAS: CORES ganhou 6 estilos (BRANCO, GELO, VERDE, VERDE E AMARELO, ROXO E ROSA, FOGO), índices 6–11 em `DisplayPrefs.waveStyle` (Components.kt `specColors`). Último APK com CI verde entregue: 3.7.155.

## 3.7.157
AUTO DJ: histórico de repetição proporcional à biblioteca (60%, 12–200) e aviso de músicas sem andamento. Vocal-sobre-vocal NÃO feito: o vocal só existe nos decks (depois dos stems), não nas faixas candidatas da biblioteca.

## 3.7.158
Biblioteca: importação mais rápida (etiquetas lidas 6 em 6, gravação na ordem), subpasta com erro não derruba mais a busca, duplicata só se o NOME DO ARQUIVO também for igual (antes músicas diferentes com etiquetas iguais "sumiam"), ordem automática após importar (TOM+BPM ou IMPORTAÇÃO, chip AUTO). Skins: ROXO PROFUNDO, OCEANO, CARVÃO E LIMA e PERSONALIZADA (matiz dos decks, tom e claro/escuro). Análise com 3 músicas em paralelo se 8+ núcleos e nada tocando. NÃO feito: estrutura no AUTO DJ, aceleração dos stems (já ajustada antes; precisa medir em aparelho).

## 3.7.160/161
3.7.160 (CI verde, entregue): chips novos da biblioteca no fim da linha. 3.7.161: contraste automático do texto sobre cor de deck (Metal.onColor), legenda dos pads em InoxMuted, botão CONFIGURAÇÃO RECOMENDADA + "MODO ATUAL" no painel MODO, linha do artista sempre reservada, busca compacta. Pendente (precisa de foto/olho do dono): títulos cortados na biblioteca, faixa preta reservada embaixo, letras pequenas dos efeitos.

## 3.7.162
Biblioteca: botão "LIMPAR TUDO" (com confirmação na própria tela; `LibraryDb.deleteAll`, `AppViewModel.clearLibrary`; não apaga arquivos do celular). Roda de Camelot e chips dos decks removidos; lista de músicas ocupa a largura toda; "SUGESTÕES" virou chip opcional (desligado por padrão). Ajustes reorganizados em 12 seções: SOM, MIXAGEM, STEMS, APARÊNCIA, TELA, PRATOS, PERFIS, IDIOMA, NOITE, BACKUP, AJUDA, SOBRE (skins e ondas em APARÊNCIA; macros e perfis em PERFIS; E2E ajustado: passos de perfis/ondas usam PERFIS/APARÊNCIA). i18n: `tools/i18n/add18.py`. **Nada visto em aparelho.** Conferir no CI: `RESUMO falhas=`, passos de AJUSTES e biblioteca.

## 3.7.162 (final) e 3.7.163
3.7.162 ficou verde só na 5ª tentativa (passo "TEXTO GRANDE e SKINS" travou 2×, instável no emulador; agora roda na tela DJ LIVE e tem marcadores "texto grande: fase"). Primeiro teste em aparelho real (Party Mix Live + tablet, 16/12/2026) trouxe 5 queixas; 3.7.163 trata:
- PAD MODE: alvos novos `d0/d1.padmode` (cicla HOT CUE → LOOP → SAMPLE → EFEITO/manobras nos pads da tela) e `d0/d1.pp1..pp4` (pad físico que faz o que o modo mostra; `AppViewModel.cyclePadMode/padFollow`). Botão "ENSINAR PAD MODE E PADS" em CONTROLADORA (`MidiHub.startPadWizard`, 10 passos). Números MIDI dos pads da Party Mix Live NÃO foram verificados: o mapa de fábrica dela vem dos números da DJ2GO2.
- Botão de fone que "só pisca": causa NÃO confirmada. Hipótese: a controladora manda o aperto em dobro. Colocado antieco de 40 ms em botões de apertar (`MidiHub.buttonEcho`). Se persistir, pedir o RELATÓRIO (linhas "Nota … -> Fone (pré-escuta)").
- Fone/falante: novo painel `SoundTargetPanel` (Ajustes › SOM): CONTROLADORA / APARELHO / OS DOIS, mostra quantos canais o Android vê na controladora e explica o que isso permite. Sem 4 canais o fone separado por USB não existe.
- AUTO DJ: o aviso "batida incerta" valia abaixo de 45% mas o AUTO DJ só desconfiava abaixo de 28% (uma música com 37% era sincronizada). Agora tudo usa `AppViewModel.GRID_TRUST = 0.45`.
**Nada visto em aparelho.**

## 3.7.164
3.7.163: CI "success" mas `RESUMO falhas=1` (o mesmo passo instável TEXTO GRANDE e SKINS, ComposeNotIdle). Não entregue como verde. 3.7.164 inclui:
- Passo TEXTO GRANDE e SKINS: pausa os decks antes (ondas animando impedem o Compose de assentar) e repete uma vez se engasgar (`calmo`).
- Botão de tempo (DJ LIVE): TOCADO, RESTANTE, TOTAL, FIM ÀS, COMPASSO (`DisplayPrefs.timeMode`, salvo em Ajustes › Tela e nos perfis).
- ENSAIAR NO FONE (painel STEMS): o fone toca a música com ganhos de stem próprios (ouvir com e sem a voz etc.), o som geral não muda; ENVIAR AO SOM passa os ganhos ao som geral. Motor: `CmdType::CueStemGain/CueStemMode`, mistura própria no barramento do fone (pré-EQ/efeitos), teste `testCueStems` em tests/native (roda local). VM: `toggleCueStems/setCueStemGain/sendCueStemsToMaster`. Passo E2E "ENSAIO DE STEMS NO FONE" (só estado).
- AUTO DJ mais suave: curva de mixagem mais suave (smootherstep), ECHO mais lento, DROP/RISER (corte seco) deixam de ser escolhidos sozinhos por salto de energia (só se o DJ escolher).
Nada disso foi testado em aparelho físico.
- Stems automáticos: a pré-separação da biblioteca começa 8 s após abrir o app (era 90 s), confere a cada 4 s (era 20 s) e só exige bateria ≥ 35% sem tomada (era 60%). Continua parando enquanto um deck toca (para não falhar o áudio). Ganho não medido em aparelho.

## 3.7.165 (e 3.7.166)
3.7.164 verde (re-execução: a 1ª falhou só porque a imagem do emulador baixou corrompida). 3.7.165:
- Stems começam junto com a análise ao carregar a música (antes esperavam a análise acabar); o `finally` da carga cancela e espera os stems antes de soltar a faixa nativa. Risco a observar na CI: análise e separação lendo a mesma faixa ao mesmo tempo.
- AUTO DJ: contagem regressiva "TROCA EM m:ss" na DJ LIVE (`AutoDj.State.waitSec`).
Ainda faltam, dependendo de dados do aparelho: LED do PAD MODE, números dos pads e do botão CC28 da Party Mix Live, causa do fone/alto-falante (RELATÓRIO do dono). Nada testado em aparelho físico.
- 3.7.165 não compilou (`cancelAndJoin` sem import, erro já conhecido de extensões); corrigido na 3.7.166 com `cancel(); join()`.

## 3.7.167
Feito sem enviar passo a passo (pedido do dono: um único push no fim).
- Controladoras: reconhecimento por modelo+nome+fabricante e apelidos (`MidiPresets.matchIn`, teste JUnit `reconheceControladorasPeloNomeDeVariosJeitos`); DJ2GO2 reconhecida com qualquer grafia; mapa guardado incompleto é completado uma vez com o mapa pronto (`merge_v1_<dev>`); PAD MODE físico (hot/loop/sample) faz o painel de pads da tela acompanhar (`syncPadMode`).
- Stems: modelo Spleeter (~80 MB) entra no APK na montagem da CI (`.github/workflows/e2e.yml` baixa de huggingface com versão fixa; se falhar, o app ainda baixa como antes) e `NeuralStems.installBundled` copia na 1ª abertura. APK fica ~130 MB (limite da Play: 150 MB; considerar Play Asset Delivery).
- Crossfader: curvas LINEAR e RÁPIDA (motor + teste nativo `testXfaderCurves`); tocar no rótulo CROSSFADER da DJ LIVE troca a curva.
- AUTO DJ: entrada alinhada à FRASE de 8 batidas (antes compasso de 4) fora dos casos de drop/ponto manual.
- Ajustes › Sobre › AVISOS IMPORTANTES (compatibilidade, audição, direitos autorais, uso ao vivo, IA, luz piscando, privacidade) — revisar com advogado. `docs/SEGURANCA_E_LICENCA.md`: plano do teste de 5 dias e proteção.
- NÃO feito nesta rodada (pedido pelo dono): skins/ondas novas e configuráveis, idiomas russo e outros (1858 textos por idioma), mais opções de pitch/controle, revisão profunda do motor do AUTO DJ (precisa do relatório do aparelho), Play Billing/teste de 5 dias (depende de decisão e do Play Console).

## 3.7.168 (preparada; enviar só depois da CI da 3.7.167)
- 15 skins novas (depois da PERSONALIZADA, que continua no índice 13: `Metal.CUSTOM_INDEX`; a skin salva de quem já usa não muda). i18n add23.
- Ondas: 9 paletas novas (NEON, PÔR DO SOL, MAR, ARCO-ÍRIS, MATRIX, ROSA E AZUL, OURO, BRASA, ESCOLHER COR), `ESCOLHER COR` com duas barras (graves/agudos) e ALTURA DAS ONDAS (70/100/130/160%) — `DisplayPrefs.waveStyle` 0..20, `waveGainPct`, `waveHueLo/Hi`, salvos em `outPrefs`. Corrigido: restaurar perfil limitava o estilo da onda a 0..5. i18n add24.
- AUTO DJ (estilo EQ): troca dos graves em 2 batidas com curva suave (antes 1, linear) e a que sai desaparece em 3 a 8 batidas com curva suave (antes 2 a 4, linear). Qualidade do som não medida em aparelho.
- 3.7.167 na CI: `falhas=3` (AUTO DJ, STEMS COM IA com OutOfMemoryError e 4 DECKS) porque o modelo embutido ficava pronto desde a abertura e a IA rodava em todas as cargas no emulador (pouca memória). Correção: `installBundled` não roda no emulador (o teste de stems continua baixando o modelo). Em aparelho real a cópia roda normalmente; uso de memória com stems em paralelo à análise NÃO foi medido em aparelho.
- 3.7.168 na CI: `falhas=1` (AUTO DJ mixa sozinho: "mixagem terminar" esgotou 40 s; a música de teste é curta). Suspeita: alinhamento à frase de 8 batidas empurrava a entrada para perto do fim da faixa curta. Correção: só usa 8 batidas quando a que entra tem folga (`use8`: sobra > batidas da mixagem + 40); senão volta ao compasso de 4. Causa NÃO confirmada; se repetir, ler a trilha "pontos:" do diagnóstico do AUTO DJ.
- 3.7.168, 2ª/3ª análise (sem rodar CI): as falhas de "sem som" (STEMS COM IA e 4 DECKS) têm como causa provável o deck A parado no FIM da faixa depois do AUTO DJ (ele é o deck que sai quando `cur == 0`) — silêncio medido, não bug de áudio. Os dois passos agora fazem `nativeSeek(0, 8 s)` antes de medir. Hipótese NÃO confirmada pela CI.
- REGRA DO DONO: não enviar a cada passo nem repetir execuções da CI sem necessidade (gasta minutos do GitHub). Juntar tudo e enviar uma vez.
- Revisão final antes do envio: corrigido `waveStyle >= 9` na linha VERDE E AMARELO/ROXO E ROSA/FOGO (com os estilos 12..20 novos marcaria índice fora da lista; agora `in 9..11`). Revisados à mão (sem compilador local) todos os trechos Kotlin alterados desde a 3.7.166.

## 3.7.169 (pedido de 17/12 à tarde)
- Relógio do cabeçalho da onda (`RemainingText`) agora usa os mesmos modos e troca ao toque (antes era um texto fixo "restante").
- Assinatura mensal pela Play (`license/LicenseLogic.kt`, `LicenseManager.kt`, `ui/Paywall.kt`), ligada só com `DJ_LICENSE=1` (workflow `publicar-play.yml`, manual). Guia: `docs/ASSINATURA_PASSO_A_PASSO.md`. Compilação desta parte **não foi testada** (sem SDK local): conferir no CI. Teste grátis da Play tem mínimo de 3 dias (o dono pediu 2).
- Pendentes que dependem de dados do aparelho: Party Mix Live (CCs dos botões BASS/TREBLE/FILTER/LEVEL, notas dos pads e LEDs, falante da controladora), velocidade dos stems.
- Repositório está PÚBLICO por escolha do dono (espaço de CI); a chave antiga `assinatura-edgard.p12` está dentro do projeto.zip: nunca usar na Play.

## 3.7.170 (pedido do dono em 17/12 18:35, a partir da lista de sugestões)
Feito: relógio pisca nos últimos 15 s; modo de visor FRASE (F3.9); botão LOOP 4 de emergência ao lado do relógio de cada deck; tom manual (segurar o tom do deck abre a lista dos 24 tons e salva na biblioteca); filtro "Energia parecida" na biblioteca (junto com tom/BPM/não tocadas); fila do AUTO DJ editável (travar como próxima, subir, descer, tirar); presets de efeitos P1-P3 por deck (tela Efeitos; entram no backup); exportar/importar mapa MIDI (tela Controladora).
Já existiam: KILL de EQ (toque no nome HI/MID/LOW), medidor de fase (pronto para entrar), ajuste de grade, monitor MIDI, histórico "não tocadas", backup de MIDI/macros/perfis/grades/hot cues.
## Pacote da Play Store (26/12/2026) — gerado aqui, entregue ao dono
- Chave de ENVIO nova criada aqui (PKCS12, alias `upload`, RSA 4096, válida até 2057), entregue ao dono com a senha e APAGADA deste
  ambiente (shred). SHA-256 (público, não é segredo): 2B:02:58:50:42:2B:45:2A:DD:6F:AC:8F:47:CE:14:5D:B8:B1:40:14:DB:21:11:4C:61:17:4F:72:40:4C:B9:A1.
  Próximas versões para a loja: o dono reenvia o .p12 + senha (ou põe em Segredos do GitHub com o repositório privado).
- .aab 3.7.205, versionCode 3007205, DJ_LICENSE=1, só arm64, 4 modelos Spleeter, ícones do repositório, LICENSE_CERT vazio
  (conferência desligada até o dono mandar o SHA-256 do certificado de ASSINATURA DO APP da Play Console › Integridade do app).
- Numeração de versão mudou para MAJOR*1000000+MINOR*1000+PATCH nos dois workflows (a antiga, *10000+*100+, voltaria para trás na 3.8.0).
- Ícone 512 e destaque 1024x500: `/tmp/loja/make_store_art.py` (a partir de icones/res/drawable-nodpi/logo_mark_dark.png).

## 3.7.205 (enviada 25/12, commit 01147da, CI: RESUMO falhas=0, APK FINAL OK, APK entregue): corrige a compilação da 3.7.204
- CI da 3.7.204 (commit e894f26) FALHOU na compilação: dentro dos inicializadores do AppViewModel, `app` é o parâmetro do construtor
  (Application) e esconde o pacote `app.djfusion`; `app.djfusion.license.LicenseUi(...)`, `lazy { app.djfusion.sync.EgSync(app) }` não
  compilam, e em funções `app.packageManager` não existe. Correção: importações (LicenseUi, Verdict, EgSync, SyncMath, LinkImport) e
  `getApplication<Application>()`. Teste novo em `InitOrderTest` acusa `app.djfusion.` em inicializador (conferido nos dois sentidos).
- **COMPILAR AQUI ANTES DE ENVIAR (novo):** a sessão alcança dl.google.com e services.gradle.org. SDK em /opt/android/sdk
  (cmdline-tools, platforms;android-36, build-tools;35.0.0; o Gradle baixou sozinho NDK 27.0.12077973 e CMake 3.22.1).
  Copiar a árvore para /tmp/gb (para não sujar /tmp/s112 com build/ e local.properties), `echo sdk.dir=/opt/android/sdk > local.properties`,
  `ANDROID_HOME=/opt/android/sdk ./gradlew --no-daemon -q :app:compileDebugKotlin -x externalNativeBuildDebug` (~5 min),
  `:app:testDebugUnitTest -x externalNativeBuildDebug` e `:app:assembleDebug` (~7 min com C++). 3.7.205: Kotlin OK, 124 testes OK,
  APK de depuração montado com libdjfusion.so (audio_host.h compilou). Sem /dev/kvm: o emulador só roda no CI.

## 3.7.204 (LOCAL, NÃO enviada): corrige o fechamento ao abrir da 3.7.201
- O CI da 3.7.201 (commit 74c9a9d) terminou "success" mas o APK FECHAVA AO ABRIR: NullPointerException em AppViewModel.kt:2854.
  A 1ª volta do laço `startPolling()` roda ainda dentro do construtor (Main.immediate) e lia `_midiClock`, declarada depois.
  O EG SYNC (3.7.202) tinha o mesmo risco (`egSyncTick` lê `_egMode`). Correção: os dois só entram com `tick > 2`.
- Teste novo `InitOrderTest` lê o código-fonte e falha se uma propriedade declarada depois de `startPolling()` for lida no laço sem
  `tick > ` na linha (conferido: falha no código da 3.7.201 e passa no corrigido).
- LIÇÃO para conferir CI: "success" não basta; exigir a linha `RESUMO falhas=0` e nenhuma `FALHA APK FINAL`.

## 3.7.203 (LOCAL, NÃO enviada): proteção de celular fraco, MODO FÁCIL, versão grátis + plano anual, traduções, loja
- **Proteção de celular fraco:** `audio_host.h` mede a carga do áudio (tempo de cálculo / duração do bloco, média de ~50 blocos) e soma
  as falhas (underruns); JNI `nativeAudioLoad`/`nativeXRuns`. `AppViewModel.perfGuard()` (a cada ~1 s, dentro do audioWatchdog): 3 falhas
  em 10 s ou carga > 85% por 5 s → desliga um por vez, com 20 s entre eles: VOCODER → MULTIBANDA → latência SEGURA; avisa e registra.
  Carga, pico, falhas e ações entram no RELATÓRIO.
- **MODO FÁCIL** (`easyMode`, pref `modoFacil`): esconde ONDAS, EFEITOS e SAMPLERS (abas, abas do tablet em pé e menu do retrato).
  Começa ligado só em instalação nova da versão da loja (`LICENSE_ENFORCED && firstInstallTime == lastUpdateTime`); quem atualiza e os
  testes automáticos ficam no completo. Troca em AJUSTES › TELA › MODO DO APP.
- **Versão grátis:** `LicenseLogic.access()` (FULL/FREE/BLOCKED); "CONTINUAR GRÁTIS" no paywall (também quando está sem internet);
  `LicenseManager.useFree()` (pref `gratis`). Na grátis: sem stems (separação não roda), sem GRAVAR, sem EG SYNC; tocar neles abre o
  paywall por cima (`PaywallOverlay`, VOLTAR À VERSÃO GRÁTIS). Botão ASSINAR na barra de cima. Cópia adulterada continua bloqueada.
- **Planos:** o produto `premium_mensal` pode ter vários planos base (mensal, anual...); o paywall lista cada um com preço, dias grátis e
  economia em relação ao mensal (`LicenseLogic.months/planLabel/savingPct`). `buy(activity, basePlanId)`.
- **Paywall traduzido** (tirado o Text do Material) + 91 textos que estavam sem tradução + 25 modelos de frase com números (templates.tsv).
- Privacidade no app e em `publicar/` atualizada (BAIXAR DE LINK, nuvem, EG SYNC, assinatura); termos com versão grátis/anual;
  `publicar/FICHA-DA-LOJA.md` nova (nome, descrições pt/en), `publicar/DIVULGACAO.md` (vídeo 30 s, série, convite de testadores, preços).
  Botões AVALIAR NA PLAY STORE e MINHA ASSINATURA/VER PLANOS em AJUSTES › SOBRE.
- Testes: LicenseFreeTest (3) + os anteriores, rodados aqui com kotlinc (22 OK). `audio_host.h` não compila aqui (Oboe só no CI).
- NÃO testado em aparelho: proteção de celular fraco, paywall com planos (precisa da Play Console), modo fácil numa instalação nova.

## 3.7.202 (LOCAL, NÃO enviada): key-lock por vocoder como padrão, EG SYNC pelo Wi-Fi, baixar músicas de link e da nuvem
- **Key-lock:** medido no laboratório (`tests/lab/keylock_bench.cpp` + `keylock_eval.py`, 20 músicas, 0,92x e 1,08x): o vocoder de fase
  ficou mais fiel que o WSOLA em 20/20 (espectro 0,68–0,81 dB contra 1,16–1,18; ataques 0,015–0,026 contra 0,115–0,140). Virou padrão:
  `pvOn_{true}` no motor, preferência nova `vocoder2` (padrão ligado), CONFIGURAÇÃO RECOMENDADA liga. Custo 3x o do WSOLA.
- **EG SYNC** (`sync/EgSync.kt`, `sync/SyncMath.kt`): protocolo próprio UDP porta 20809. Líder anuncia por difusão 4x/s; seguidor
  pergunta 5x/s e estima o relógio do líder pela resposta de menor ida e volta (como NTP); cada aparelho desconta o próprio atraso de saída.
  No seguidor, o deck que manda acompanha andamento (dobro/metade) e fase com o mesmo controle do SYNC entre decks (ajuste de até 3,5%,
  salto se errar mais de 0,08 batida por 1,5 s) + AJUSTE manual ±100 ms. Painel na tela MIDI. Permissões CHANGE_WIFI_MULTICAST_STATE e
  ACCESS_WIFI_STATE. Testado aqui com o código real em duas redes isoladas (namespaces Linux): erro do relógio < 0,2 ms; sem atraso de
  rede simulado (o kernel daqui não tem netem). Não fala com o Ableton Link nem com outros apps. Só roda com o app na frente.
- **Músicas da nuvem e de link** (`data/LinkImport.kt`): IMPORTAR com arquivos do Google Drive/OneDrive/Dropbox (provedor que não é
  local) faz cópia em "Musicas da nuvem" para tocar sem internet. BAIXAR DE LINK na biblioteca: Google Drive (vira
  drive.usercontent.google.com/download…&confirm=t), Dropbox (dl=1) ou link https direto; reconhece o tipo pelos primeiros bytes,
  recusa página HTML, limite 400 MB, salva em "Musicas baixadas". Recusa YouTube, Spotify, SoundCloud, Deezer, redes sociais etc.
- Testes: SyncTest (5), LinkImportTest (6) — rodados aqui com kotlinc 2.0.21 + JUnit (11 OK). Traduções: 31 textos x 6 idiomas.
- NÃO testado em aparelho: som do vocoder, EG SYNC entre POCO e tablet, download real do Drive/Dropbox.

## 3.7.201 (enviada 25/12, commit 74c9a9d): grade pela rede, loop de saída, corte no "1", equalizador gráfico, Compartilhar/Abrir com, relógio MIDI

Pedido do dono (25/12 00:46): itens 1, 2 e 4 da lista de melhorias + "melhorar áudio/mixagem/sistema inteligente", "bom equalizador",
"possibilidade de 4 [decks]", "integração com outros apps, drivers".
- **Grade (AppViewModel.analyzeGrid)**: com a rede Beat This baixada, mesmo abaixo de 0,6 de confiança (≥ 0,3), se ela concorda no andamento
  (≤ 1%) e discorda da fase em ≥ 1/4 de batida, vale a fase dela. Medido (madmom, música inteira): s18 clássica -230 ms → rede +6 ms;
  nas outras com grade da rede, a diferença entre as duas é ≤ 20 ms (fica a clássica). s12: a rede não gera grade — segue errada.
- **Loop de saída (AutoDj.mix)**: se a que sai não tem batidas até o fim musical para a mixagem inteira, loop das últimas 16 (ou 8) batidas
  cheias até o fim da mixagem; desliga no fim. `vm.autoLoop/autoLoopOff`.
- **Andamento incompatível**: alterna ECO e CORTE seco no "1" (antes só ECO; o `.let` final já convertia FILTER/WASH em ECO).
- Energia da noite: JÁ EXISTIA (modo NOITE PROFISSIONAL, padrão). 4 decks: JÁ EXISTIAM (A/B na frente, C/D atrás, botão A⇄C / B⇄D).
- **Equalizador gráfico do som geral**: 10 bandas (31 Hz–16 kHz, pico RBJ Q 1,41, ±12 dB) no motor antes do limitador (só as músicas);
  `setGraphicEq`, JNI `nativeSetGraphicEq`, prefs `geq0..9`, painel em AJUSTES › SOM com 8 predefinições (GEQ_PRESETS). Teste nativo:
  +12,0 dB em 62 Hz, +0,0 dB em 1 kHz.
- **Integração**: receber músicas de outros apps (SEND / SEND_MULTIPLE / VIEW audio/*): `MainActivity.handleShared` + `vm.importShared`
  copia para "Musicas recebidas" (permissão temporária) e importa. **Relógio MIDI de saída** (MidiHub.setClock/clockTempo, thread de
  prioridade máxima, 24 PPQN + START/STOP) seguindo o deck que manda; painel em CONTROLADORA. Traduções nos 6 idiomas.
- **Laboratório (20 músicas do dono)**: grade pela rede (v4) 76,1 → 78,7 (t11 43,5→77,5, t12 45→62,5). Estilo STEMS medido pela 1ª vez com
  stems HTDemucs (v5): 65,6 — a bateria de B trazia o BUMBO (grave) e os dois bumbos batiam juntos (graves juntos 10,2 batidas). Correção:
  `stemFrame` também troca os graves do EQ (bumbo de B sem grave na fase 1; `bassKnobs` de potência constante na troca) → v6 77,2
  (graves juntos 0,3). Laboratório: `--rede`, `--stems`, `--estilo-stems`, `--stems-antiga`.
- NÃO adotado: Ableton Link (licença do SDK: GPL ou acordo com a Ableton). NADA testado em aparelho (relógio MIDI e Compartilhar
  dependem de outro app/aparelho para conferir).
## 3.7.200 (LOCAL, NÃO enviada): o que faltava da especificação — presença, pico verdadeiro, PONTE

- **Sidechain de presença (voz, 2–4 kHz)** no mesmo `setSidechain`: o motor segue a faixa de 2 a 4 kHz da que entra (passa-alta 2 kHz +
  passa-baixa 4 kHz, envelope 10/150 ms) e afunda um pico de 3 kHz (Q 0,9) na que sai, até -6 dB × profundidade (0,7 no AutoDj → -4,2 dB),
  coeficientes por bloco. Teste nativo: -3,1 dB na presença de A com a "voz" de B (desligado 0 dB).
- **Pico verdadeiro**: `energy.h analyzeTruePeak` (4x por sinc com janela de Hann, 24 pontos, só a até 3 dB do pico das amostras):
  seno de 12 kHz a 45° → -0,9 dBTP (real -0,9; amostras -3,9). 10 min = 0,2–0,3 s. JNI `nativeAnalyzeTruePeak`, banco v10 (`tpeak`),
  `DeckUi.truePeak`; `applyTrim` nunca leva os picos a mais de +3 dBTP (o limitador segura até aí sem bombear).
- **PONTE** em `TrackShape.sections` (tipo 8): parte média (verso/instrumental) de até 32 batidas na segunda metade, entre dois
  refrões/drops, depois de pelo menos dois. Cor nova em SECTION_COLORS; tradução já existia. Teste `ponteDepoisDoSegundoRefrao`.
- NÃO feito: medir a troca por stems (3.7.199) no laboratório (precisa separar stems das 20 músicas, ~1 h aqui). NADA testado em aparelho.
## 3.7.199 (LOCAL, NÃO enviada): troca CIRÚRGICA por stems em 3 fases + docs/ARQUITETURA_AUTODJ.md

Especificação colada pelo dono (24/12 18:23). Achado: com os stems das duas prontos (o normal, a próxima carrega cedo), o estilo
automático padrão JÁ é STEMS (chain `bothStems -> Style.STEMS`) — ele é o mais usado no aparelho, não o EQ do laboratório.
- `MixRules.stemFrame` (função pura, testada): FASE 1 só a bateria de B com passa-alta ~66 Hz, A completa; FASE 2 no início de frase
  (eqSwapBeat) troca de BAIXO em 1 batida, melodia de B em 4 batidas, passa-alta abre; FASE 3 em `vocalIn` a voz de A sai em 1 batida e
  só depois entra a de B (sobreposição zero por construção), A sai pelo crossfader e ganha eco (efeito 1) nas últimas 4 batidas.
- `MixRules.vocalEntry`: primeira batida (de 4 em 4) em que a voz de A fica quieta 4 batidas, pelo envelope da voz separada de A (dc.vocal);
  sem trecho quieto, corta a voz de A pelo stem 8 batidas depois do mínimo (em vez de loop instrumental: mesma garantia).
- AutoDj: setup (stems de B: só bateria; filtro 0,6), laço usa stemFrame, fim: restoreFx, filtro de B 0,5, stemPreset(other, 0).
- Testes: `trocaPorStemsTresFases`, `vozDeBEntraQuandoADeACala`. NÃO medido no laboratório (precisa separar stems das 20 músicas,
  ~1 h de CPU aqui) e NADA testado em aparelho.
## 3.7.198 (LOCAL, NÃO enviada): sidechain de DJ + comparação com a lista "AutoDJ que vence um humano"

Pedido do dono (24/12 17:30): conferir a lista (grade dinâmica, Camelot, estrutura, stems, frases 8/16/32, EQ dinâmico e sidechain,
LUFS, motores DSP/MIR/decisão, stack) e resolver o que falta.
- JÁ EXISTIA: grade com andamento variável; tom/Camelot no rank; estrutura (intro/verso/break/drop/saída) e frases 8/16/32; stems
  (Spleeter ONNX em segundo plano, estilo STEMS troca voz+baixo; a próxima música carrega uma música inteira antes da troca, stems prontos);
  AUTO-GAIN por LUFS + limitador; motor C++/Oboe com WSOLA e vocoder de fase; decisão (rank, estilos, entrada/saída).
- FALTAVA: **sidechain**. `Engine::setSidechain(out, key, depth)`: segue os graves da que entra (depois do EQ/volume/crossfader dela,
  então não age enquanto os graves dela estão cortados) e afunda a prateleira de graves do EQ da que sai em até -18 dB × profundidade,
  por bloco. JNI `nativeSetSidechain`; AutoDj liga (0,7) nos estilos EQ/FILTRO/ECO e desliga no fim e no stop(). Teste nativo
  `test_sidechain`: -10,8 dB nos graves de A no bumbo de B (desligado: 0 dB). Laboratório v3: média igual (76,1), efeito sutil.
- NÃO adotados (motivo): Rubber Band (GPL/comercial), Elastique (comercial), Essentia (AGPL), Superpowered/JUCE (licença paga, trocaria o
  motor inteiro); aceleração NNAPI/GPU para stems (sem aparelho para testar travamentos em cada fabricante).
- NADA testado em aparelho.
## 3.7.197 (LOCAL, NÃO enviada — o dono pede o envio): ciclo DJ Ouvinte com 20 músicas reais

- Laboratório no formato do dj-ouvinte (`--ouvinte`, `--ordem-bpm`), `app_choices.h` (cópia de TrackShape + planStart + entrada do mix),
  `beat_this_port.py` (cópia de BeatThis.kt). Avaliador independente: madmom, HTDemucs ONNX público (adowu/htdemucs-onnx), BS.1770.
- **Grade (bpm.h)**: comparada ao madmom na música inteira, a fase caía no contratempo/quarto de batida em 5/20 (chimbal e acordes fortes no
  contratempo). Em 110–150 BPM a fase agora vem da curva dos GRAVES (+0,2 agudos): 15/20 → 18/20 certas; s06 (95 BPM, hip-hop) intacta.
  Sem acerto ainda: s12 e s18. Teste nativo `test_phase_offbeat` (antes 232 ms, agora -3 ms).
- **Drop na troca (AutoDj.dropOf)**: procurava o drop mais forte da música inteira — a que entra começava nas batidas 400–716 (pulava 3–5 min).
  Agora o primeiro drop (até 128 batidas depois de a música pegar).
- Notas: v0 72,7 → v1 76,1. v2 (parte cheia de B na troca) baixou a 75,6 e foi revertida.
- Achados SEM correção: a rede Beat This (small0.onnx) dá confiança 0,35–0,48 nessas músicas (o app exige 0,6) ou falha em 9/20: no celular
  a grade é quase sempre a comum. Buracos de volume quando B entra na intro (t04, t06 com drop novo, t17). t16 (B 9% mais rápida) 170 ms.
  t19 é FADE (118 → 95 BPM): legítimo.
- NADA testado em aparelho; o laboratório não reproduz a escolha da próxima música, a trava de fase e o ouvido em tempo real.
## 3.7.196 (enviada): reparo de áudio danificado, laboratório do AUTO DJ com áudio real, curva corrigida por medição, GRAVAR

Pedidos do dono (24/12): texto some do GRAVAR; não corrige áudio danificado; mixagem precisa de afinação; "forma de você tocar, escutar e ajustar".
- GRAVAR: aceso o botão fica vermelho e o texto também era vermelho (sumia). Agora branco, "● REC m:ss".
- `core/repair.h` (`repairAudio`), chamado em `TrackBuilder::finish()` (todas as faixas, uma vez, fora do tempo real): desvio DC; falhas de silêncio digital de 1–50 ms cercadas de som (preenche com o trecho anterior); estalos isolados ≤0,5 ms (2ª diferença 25× acima da mediana local E trecho de 1 ms antes/depois liso — ataque de caixa/chimbal não conta); estouro (3+ amostras no teto ≥32000, até 5 ms: −3 dB na faixa e topo reconstruído por Hermite). Teste nativo `test_repair` (música limpa intacta byte a byte; 10/10 estalos; 4/4 falhas; estouro e DC). 10 min de música = 0,5 s aqui. JNI `nativeTrackRepair` + aviso na tela "Áudio danificado reparado em …".
- `tests/lab/autodj_lab.cpp` + `gen_songs.cpp` + LEIA-ME: laboratório no computador com o MESMO motor/decodificador/análise do app e cópia fiel de `proFrame`; grava mix/só A/só B e mede lag, graves juntos, abertas, buraco/pico, nota. Opção `--antiga`.
- Achados do laboratório e correções em `MixRules.proFrame`: (1) a que entra era INAUDÍVEL na construção (−60 a −22 dB: passa-baixa em 340 Hz + graves cortados + volume baixo) → degraus de 25% a 50% do crossfader e passa-baixa começando em ~2,3 kHz; (2) a que sai perdia médios antes da troca → médios só caem depois; HP antes da troca só no subgrave; (3) **vale de −20 dB nas duas no meio da troca de graves** (botão do EQ é em dB, troca era linear no botão) → `eqKnobForGain` (inverso exato de `eqDb`) + `bassKnobs` de potência constante, também no ECO.
- Notas (sintéticas, 4 transições): 16 batidas 57,8→94,4; 32: 80,5→95,0; 64: 92,5→87,4 (sem buraco; 1 batida de cruzamento de graves contada pela régua).
- NÃO testado em aparelho nem com músicas reais do dono. Sem prints novos, a revisão de UI/UX não avançou.
## 3.7.195 (LOCAL, NÃO commitada — aguardando o dono pedir o envio): itens do roteiro "EG MIX" que faltavam

Conferido contra o roteiro colado pelo dono (19/12 22:28). JÁ EXISTIA: trava de fase durante a mixagem; "ouvido" de bumbo (janela 2,2 s, corrige só com medidas concordando); estilos por contexto com motivo no relatório; curvas por batida (3.7.192); filtro com varredura logarítmica (o botão do motor já é exponencial em Hz); FADE só em último caso (3.7.194).
ACRESCENTADO:
- `BeatThis.fitGrid`: período inicial = média dos intervalos a ±25% da mediana + busca fina (±3%, passo 0,05%) por coerência de fase + contagem ABSOLUTA recalculada a cada passada. Simulação (400 batidas, quantização 20 ms, 6% perdidas, 15 falsas): confiança antiga 3–19% (o app caía calado na grade DSP), nova 96–98%, período exato de 60 a 199 BPM. Teste E2E existente conferido em Python (120 BPM, "1" em 57 739 vs 57 600 esperado).
- Ouvido: com as duas grades ≥ 0,60, correção pequena (≤ 60 ms) não é aplicada (só registra); erro grande (meia batida, 3 medidas) ainda corrige.
- Andamento variável → até 16 batidas, FILTRO/ECO (antes 32 com graves). Tons distantes (≥3) → até 16 batidas, FILTRO/ECO alternando (STEMS se prontos).
- Voz (médios) da que entra protegida (−16 dB) até a troca no `proFrame` (EQ/FILTRO) e no DROP.
- `tools/lab_curvas.py` + teste `nuncaDuasAbertasSemFiltro`: batidas com as duas audíveis (≥50%) e nenhuma filtrada — antiga 5,75/11,25/22,25 (16/32/64 batidas), nova 0.
NÃO FEITO (precisa das músicas do dono e/ou outro computador): laboratório de áudio real (render offline do set, madmom, HTDemucs, BS.1770, Audiobox), MP3 antes/depois, grade local no cue de entrada, penalidade de mistura curta no simulador (o planejador só escolhe a técnica, não a duração), Demucs na janela da transição (o app usa Spleeter na faixa inteira).
## 3.7.194 (enviada): varredura + causas reais de "AUTO DJ soa como fade"

- **PLANEJADOR (ligado por padrão) podia trocar a mixagem por FADE ou CORTE** quando a nota prevista ≥70 (styleFromTech 0/4). Agora só pode escolher EQ, FILTER, ECHO ou STEMS.
- **Estilo ECO tocava as duas com graves juntos** e era só crossfade. Agora: a que entra sem graves, troca de graves aos 60% (`bassSwap`), passa-alta na que sai; reset de EQ/filtro no fim.
- `proFrame`: a que entra começa abafada mas audível (filtro 0,15 ≈ 340 Hz, antes 0,08 ≈ 150 Hz, quase muda com os graves cortados).
- `setEq/setFilter`: valor igual não atualiza o estado da tela (o AUTO DJ chama ~30×/s) — menos trabalho na UI durante a mixagem.
- Varredura: testes nativos OK (225.630); log do CI 3.7.193 sem exceções/ANR/JNI; só avisos de API MIDI obsoleta (sem efeito). Nada ouvido em aparelho.
## 3.7.193 (LOCAL → enviada agora): barra de rolagem fora dos botões

- `scrollWithBar()`: a barra ficava POR CIMA dos botões/textos. Agora o conteúdo ganha uma calha de 10 dp à direita (`padding(end = 10.dp)` dentro da rolagem) e a barra desenha só nela (4 dp, trilho cinza translúcido).
- Auditoria estática de UI feita só por leitura de código (sem tela): menor fonte em uso 10 sp (24 usos, áreas densas do DJ LIVE/biblioteca), restante 11–28 sp. NÃO foi possível conferir enquadramento de textos/botões em aparelho; isso exige prints do dono (cada tela) ou revisão num aparelho.
## 3.7.192 (LOCAL → enviada agora): AUTO DJ mixa de verdade (construção, degraus, troca de graves, filtros)

Diagnóstico (pedido do dono, 19/12 13:04): EQ só trocava os graves em 2 batidas sem filtro, com crossfader suave contínuo e médios/agudos das duas quase cheios; FILTER era crossfade suave + passa-alta na que sai; rodízio de baixa confiança incluía FADE.
- `MixRules.proFrame(tb, beats, swapBeat)` (testado): CONSTRUÇÃO até a troca (a que entra sobe em DEGRAUS de 4 batidas até 55%, sem graves, abafada por passa-baixa que abre; a que sai afina), TROCA dos graves (`bassSwap`, 1,5 batida em mistura ≥32) e SAÍDA (passa-alta varre até 0,92 na que sai).
- Estilos EQ e FILTER usam o mesmo quadro (FILTER troca os graves aos 60%); resets de filtro/EQ no fim.
- Escolha de estilo: FADE só com `k==null && shaky`; baixa confiança → rodízio ECHO/FILTER/WASH; voz forte nas duas (`vocal≥0,35`) → STEMS (ou FILTER sem stems).
- Não feito: "intenção" por energia (tensão/liberação) além do que já existia; valores (55%, 60%, 1,5 batida) são estimativas. NADA ouvido nem testado em aparelho.

## 3.7.191 (LOCAL → enviada com o próximo push): rolagem, duração da mixagem visível, aviso falso de controladora

Pedidos do dono (print de 19/12 12:07): (1) barra de rolagem; ao rolar com o dedo em cima dos botões eles disparavam; (2) "não foi incluído quantos tempos de mixagem no AUTO DJ: 4,8,16,32,64,128"; (3) aviso ⚠ ao abrir.
- `ScrollBar.kt`: `Modifier.scrollWithBar()` (barra fina sempre visível) aplicado em AJUSTES, AUTO DJ, CONTROLADORA e BIBLIOTECA.
- `TapOnRelease` (Components.kt): nas telas AJUSTES, AUTO DJ e CONTROLADORA o botão só age ao SOLTAR (toque), não ao encostar; assim dá para rolar arrastando sobre ele. DJ LIVE continua agindo no toque (latência).
- AUTO DJ: a linha de duração (AUTO 4 8 16 32 64 128) já existia, mas ficava no fim de um painel longo; agora é painel próprio "DURAÇÃO DA MIXAGEM" logo no topo.
- Aviso "Controladora quase sem mapa" com "Chordality": era app de MIDI virtual (TYPE_VIRTUAL). Dispositivos virtuais saem da lista/avisos (`MidiHub.refreshDevices`).
- Cabeçalho: "EDGARD GUARDA" sumia nos skins claros (cor fixa clara); botões do painel VERIFICAR cortavam "CONTROLADORA" (fonte 12, sem padding).
- NÃO testado em aparelho. "AUTO DJ não funciona/mixagem precária": sem causa identificada; precisa do RELATÓRIO logo após o problema.

## 3.7.190 (LOCAL — vai junto com a 3.7.189 no mesmo envio): estrutura musical, confiança, ranking e troca de graves

O que muda (tudo no AUTO DJ; nada visível na tela além do texto do "porquê" da sugestão):
- **Fase 1 – estrutura (`TrackShape.structure`)**: curva de NOVIDADE por compasso usando as 3 bandas (graves/médios/agudos, em escala log), comparando 4 compassos de depois com 4 de antes. Acha a **frase dominante (8/16/32 batidas) e o deslocamento dela** na própria música (não assume que a frase começa na batida 0), as batidas de mudança, o início da parte principal (`mainBeat`) e se há um **drop** (`hasDrop`: energia salta ≥35% depois de trecho fraco). `Structure.snapNear/snapDown` encaixam um ponto na grade de frases; `exitBeat` acha a última mudança onde a energia cai (<80%) nas últimas 96 batidas.
  - `planStart`: se a saída por graves/queda não achou nada, usa `exitBeat` da estrutura; a saída e o início de mistura caem no início de frase REAL da música que sai.
  - `mix`: a entrada da que chega é encaixada no início de frase dela (só se a 8 batidas ou menos do ponto já escolhido, só quando a música tem folga).
  - Música curta (<24 compassos), plana ou sem grade: devolve null e tudo segue como antes. Confiança < 0,25 também ignora.
- **Fase 2 – confiança da grade**: < 30% (ou andamento incompatível) agora faz rodízio ECHO/FILTER/WASH/FADE em vez de sempre ECHO; 30–45% segue FILTER e ≤16 batidas (3.7.189). Nova `TrackShape.refinePhase`: em análise NOVA com confiança < 45% afina a fase da grade (até ±80 ms) pelos ataques dos graves, só se melhorar >10%.
- **Fase 3 – rank**: voz sobre voz (as duas ≥35% cantadas) tira até 25%; bônus de 4% se a próxima tem drop claro; tira 15% se as 3 últimas já eram do mesmo gênero; sorteio pequeno já existia. Colunas novas no banco (v9): `vocal` (média da voz separada, gravada quando os stems da faixa ficam prontos) e `dropy` (calculado na análise / na primeira carga). Faixas antigas ficam neutras até serem carregadas.
- **Fase 4 – troca de graves**: `MixRules.bassSwap` (mistura ≥32 batidas troca em 1,5 batida com curva mais íngreme; curta mantém 2) e `bassDuck` (graves da que sai caem 8% nas 4 batidas antes da troca). Estilo STEMS também é escolhido quando os tons chocam (dist≥3) e os dois decks têm stems.
- Testes novos: `TrackShapeTest` (estrutura, snap, saída, drop, fase), `MixRulesTest` (curvas). Banco v8→v9 só acrescenta colunas.
- **NÃO testado em aparelho nem ouvido**: nada disso foi validado em som real; a estrutura foi conferida só com músicas sintéticas. Limiares (0,25 de confiança, 1,3×, 35%) são estimativas.

## 3.7.189 (LOCAL, ainda NÃO enviada ao GitHub — acumular com o próximo lote)

- Grade de batida entre 30% e 45% de confiança: a fase pode estar errada, então a mistura fica curta (máx. 16 batidas) e usa FILTRO (perdoa batida meio fora) em vez de troca de graves precisa. Reverte em parte a 3.7.184 (que usava EQ de até 32 batidas); motivo: análise externa (colada pelo dono em 19/12) e risco de batidas desencontradas. Não medido.
- Ideias da análise externa AINDA NÃO feitas: detecção de estrutura por fluxo espectral/novidade (introEnd/drop/outro/phraseLength no banco), correção de fase do beatgrid em segunda passagem, fator de confiança de batida da candidata no `rank` (TrackRow não guarda a confiança), penalidade de gênero recente, instrumentação de callback/xrun com log.

## 3.7.188 (escolha da próxima música por estilo do som)

- **Brilho do timbre** (0 a 1; 0 = som escuro/grave, 1 = agudo/brilhante): função nativa `analyzeBrightness` (energy.h) + JNI `nativeAnalyzeBrightness`; coluna nova `bright` na biblioteca (banco v8, só ACRESCENTA coluna, nada é apagado nem reanalisado em massa). Faixas novas medem na análise; faixas antigas medem ao serem carregadas num deck (e ficam gravadas).
- **AUTO DJ:** a nota de cada candidata é multiplicada por 0,85–1,00 conforme a diferença de brilho para a música que toca (só quando as duas têm medida; sem medida = neutro). Peso máximo de 15%.
- Teste nativo `test_brightness` (seno de 110 Hz → 0,00; 6 kHz → 0,79).
- **Limite:** brilho é uma medida simples (agudos em relação ao volume), não um "estilo" completo como o do artigo; não medido em música real.

## 3.7.187 (drop swap, da pesquisa de mixagem)

- No estilo EQ (troca de graves), quando a música que entra tem um drop claro (`dropOf`), a entrada é calculada para o drop cair exatamente na troca dos graves ("drop swap"/double drop do artigo EURASIP 2018). Sem drop claro, ou com ponto de entrada marcado à mão (hot cue 7), nada muda.
- **NÃO feito:** escolher a próxima música pelo "estilo do som" (descritor espectral). Exige análise nova no C++ e coluna nova no banco da biblioteca; sem aparelho para medir, ficou de fora. Hoje a escolha segue tom, andamento, energia, gênero e modo.
- Nada ouvido nem medido em aparelho.

## 3.7.186 (pesquisa de mixagem: EURASIP 2018, Zehren 2020, Kim 2020, cursos e guias; ver docs/TECNICAS_DE_MIXAGEM.md)

- **Troca de graves E agudos** no estilo EQ (como no artigo EURASIP): a que entra sobe com agudos a 35% e abre junto com os graves no ponto da troca; os da que sai caem a 30%. Os agudos da que entrou voltam ao normal no fim.
- **Início em múltiplo de 32 batidas** (8 compassos) quando a mistura tem 32 batidas ou mais e não há saída marcada pela estrutura; senão cai para múltiplo de 16 como antes.
- Pesquisa registrada em `docs/TECNICAS_DE_MIXAGEM.md` (vídeos do YouTube NÃO foram assistidos).
- **NÃO feito:** entrada 16 compassos antes do drop, escolha da próxima música pelo estilo do som. Nada ouvido nem medido em aparelho.

## 3.7.185 (o que ainda faltava do pedido de 18/12 18:16)

- **Tempo da mixagem em BATIDAS:** as setas ao lado do crossfader (antes em segundos) agora percorrem AUTO, 4, 8, 16, 32, 64 e 128 batidas ("MIX 16"). Também aparecem na tela em pé (retrato), onde não existiam. Preferência nova `mixBeats`; o AUTO DJ usa esse valor por cima das durações marcadas.
- **Samplers:** laser (duas vozes), 808 (estalo e saturação), tom (harmônico e clique) e palma (mais corpo e cauda) refeitos, além dos cinco da 3.7.184. Não ouvido; teste nativo de nível/pico passou.
- Correção de registro: BLOQUEAR música no AUTO DJ, MONTAR NOITE (fila com curva de energia) e faixas de pitch até ±100% JÁ existiam; estavam listados como "não feito" por engano.
- **Continua NÃO feito:** onda colorida por stems, efeito por stem, ensaio de transição com duas faixas, ~97 textos longos ainda só em português nos outros idiomas, idioma russo (a pedido, fica de fora), layout de tablet, causa real da travadinha (sem medição), loop de saída de 16/32 batidas no AUTO DJ.

## 3.7.184 (pedido de 18/12 18:16: mixagem de verdade, 128 batidas, travadinha, visual, samplers)

- **AUTO DJ, DURAÇÃO:** voltou a opção **128** (4, 8, 16, 32, 64, 128 e AUTO). A lista salva aceita 128.
- **Mixagem em vez de fade:** antes, qualquer música com confiança de batida abaixo de 45% (ex.: 40%) entrava "sem acertar o andamento" e com ECO curto, o que soa como fade in/out. Agora só abaixo de 30% (o mínimo para existir grade) é assim. Entre 30% e 45% o app casa o andamento (sync), usa troca de graves (EQ) e limita a mistura a 32 batidas. Tons que chocam (distância ≥ 3) no mesmo andamento usam batida casada + FILTRO, não eco. Eco continua só para andamentos incompatíveis. **Não medido em música real nem em aparelho.**
- **Travadinha (hipóteses, sem medição):** folga do buffer de áudio no modo NORMAL de 24 ms para 40 ms; ao detectar falha de áudio (xrun) o buffer cresce 2 rajadas (era 1); enquanto algum deck toca, a análise em segundo plano usa 1 música por vez (era 2). Se continuar travando, mudar LATÊNCIA para SEGURA em Ajustes e enviar o relatório.
- **Visual:** ondas PICO+RMS em cinza claro viram padrão (aplicado uma única vez a quem atualiza; depois a escolha vale) e o fundo padrão é preto puro (OLED).
- **Samplers:** bumbo (clique de ataque), caixa (dois tons + ruído largo), hi-hats (estilo 808, seis osciladores inarmônicos), rim e prato refeitos. Nomes e durações iguais. Qualidade do som **não medida**; teste nativo passou (picos/níveis).
- **Cores:** fundo preto puro e painéis mais escuros nas skins escuras padrão.

## 3.7.183 (revisão pedida em 18/12 16:04: tom, batida incerta, VERIFICAR, ONDAS, UI)
- Tom: `analyzeKey` agora mede a "segunda melhor" ignorando o tom RELATIVO (Dó maior x Lá menor, mesmo número no Camelot), que antes derrubava a confiança abaixo de 0,35 e escondia o tom. A biblioteca mostra o tom provável com "?" (`LibraryRow.keyGuess`, KeyChip guess) em vez de "—"; o cabeçalho da ONDAS também. Na primeira abertura (`algoritmo_tom` < 2) os tons com confiança < 0,35 são apagados (`resetWeakKeys`) para a análise automática medir de novo. Teste nativo `test_key` (sintético: acordes de Dó maior e Lá menor) — NÃO foi medido em músicas reais.
- Batida incerta: o detector de BPM NÃO foi alterado (sem músicas reais para medir). O aviso agora explica o que fazer e oferece CONFIRMAR GRADE (`setBeatGrid` com confiança 1, guardado; o aviso não volta para a música).
- VERIFICAR: botões do rodapé (RELATÓRIO, LIMPAR TUDO, CONTROLADORA, FECHAR) na MESMA linha; botões de cada aviso trocados por Button/OutlinedButton do Material (APAGAR AVISO + ação), porque os MetalButton não apareciam dentro da janela no aparelho do dono (screenshot de 18/12 16:04).
- ONDAS: chips em grupos separados por traço fino (mapa · loops/roll · fone/voltar/slip/quantize · GRADE ▸ recolhida); chips maiores (7 dp de folga); legenda atualizada.
- UI: fontes de 9 sp → 10 sp (cabeçalho do Browser, abas de pads, medidores); 8 textos novos traduzidos em 6 idiomas (Paywall, Biblioteca, botões do VERIFICAR).
- E2E: tolerância do teste do SLIP de 0,3 s para 0,6 s (o relógio do emulador oscila: 0,25 s e 0,40 s com o mesmo código).
- Ainda em português nos outros idiomas: ~35 textos longos de ajuda em Ajustes/Controladora/Auto DJ. Nada testado em aparelho.

## 3.7.182 (aba ONDAS, etapa 3 de 3: PRÉ-OUVIR independente no fone)
- Motor (C++): voz de pré-escuta própria (`Engine::previewStart/previewStop/previewPos`, comandos `PrevLoad/PrevPlay/PrevStop`, struct `PrevVoice`). Lê a mesma faixa do deck (shared_ptr guardado em `currentP_` e liberado pelo mesmo mecanismo `retired_`), numa posição independente, e soma SÓ no barramento do fone (`hp`, e no lado esquerdo do SPLIT CUE); nunca entra no som geral nem move o deck. Para sozinha em 30 s ou no fim da faixa; rampa de 4 ms (rampStep_).
- JNI: `nativePreviewStart/Stop/Pos`. Kotlin: `vm.previewMode/previewDeck/togglePreviewMode/previewAt/previewAtSeconds/stopPreview/previewEnded`.
- Aba ONDAS: botão PRÉ-OUVIR; ligado, tocar na onda, visão geral, seções, cues e SAÍDA toca o ponto só no fone (PRÉVIA m:ss no cabeçalho do deck); PARAR PRÉVIA.
- Teste nativo novo `testPreview` (hp tem o tom, som geral zero, deck não anda, para com stop e no tempo máximo); `run_ci.sh` completo passou localmente (ASan/UBSan, sem alocação, TSan).
- NÃO feito (precisa de motor/medição a mais): onda colorida por stems (só existe a curva de voz), efeito por stem, ensaio de transição com duas faixas.
- Nada testado em aparelho. Só se ouve com fone/saída de fone ou SPLIT CUE.

## 3.7.181 (conserto de compilação da 3.7.180: faltava o import de detectTransformGestures; sem mudança de comportamento)

## 3.7.180 (aba ONDAS, etapa 2 de 3: grade, zoom, frases, energia)
- Chips por deck: EDITAR GRADE (abre o editor já existente), BPM ×2 / BPM ÷2 (`gridScale`, 30..300 BPM, respeita grade travada), 1º TEMPO AQUI (`gridFirstBeatHere`), pulos ◀16 ◀4 4▶ 16▶ (`jumpBeats`, com VOLTAR). Todos bloqueados pela TRAVA.
- Zoom por pinça na onda (`stepWaveZoom`, mesmo índice/prefs do botão ZOOM).
- Cabeçalho mostra FRASE n · batida/16 (a partir do primeiro tempo da grade).
- `EnergyStrip`: faixa fina de energia (160 colunas, soma das 3 bandas do `wave`), traços a cada 16 batidas (mais fortes a cada 64) e posição atual.
- "Salvar a vista": zoom e estilo da onda já eram guardados em prefs; nada novo.
- Falta a etapa 3. Nada testado em aparelho.

## 3.7.179 (aba ONDAS, etapa 1 de 3: pré-escuta e controles)
- Sob cada onda: FONE (liga o PFL do deck), VOLTAR (desfaz o último pulo feito pela aba: `jumpTo/jumpBySeconds/undoJump`), SLIP, ROLL ½ e ROLL 1, QUANTIZE (liga/desliga e mostra o estado).
- Segurar uma CUE liga um loop de 4 batidas a partir dela (`cueLoop`); de novo desliga.
- ENSAIAR SAÍDA NO FONE (`rehearseInHeadphones`): liga o FONE do deck, vai às últimas 16 batidas antes do fim musical e toca; só funciona com o fader do deck <= 5% (senão avisa). NÃO usa motor separado: é o PFL do próprio deck; o crossfader não é considerado (conservador).
- Embaixo: knobs FONE e MIX FONE e botão TRAVA (`wavesLocked`, guardado em prefs `waves_lock`): travada, tocar na onda/visão geral/mapa/loops/roll não faz nada e avisa.
- Etapas 2 (grade, zoom, frases, energia) e 3 (pré-escuta por toque com motor próprio, stems na onda) ainda não feitas. Nada testado em aparelho.

## 3.7.178 (pedido de 18/12 10:40: loop, avisos, aba ONDAS)
- Loop do deck (`EmergencyLoopChip`, DjLiveScreen.kt): um toque liga LOOP 4; cada toque seguinte dobra (8, 16, 32, 64, 128) e depois desliga; segurar desliga na hora; se o tamanho não couber (fim da música), desliga.
- VERIFICAR: botão APAGAR AVISO em cada aviso e LIMPAR TUDO (`dismissProblem`/`dismissAllProblems`). Aviso apagado só volta se o problema sumir e reaparecer; apagar "Som reiniciado" zera o contador e "O app fechou" limpa o registro de fechamentos.
- Aba ONDAS (`StackedWavesScreen`): cabeçalho com música/artista, FALTA, ENERGIA, BPM e tom; toque na onda pula, toque e segure muda o estilo; sob cada onda o MAPA (`DeckMapRow`): partes da música (a atual acesa, toque vai até ela via `vm.seekToFrame`), cues, LOOP 4/8/16/32 e SAÍDA; faixa ENTRE AS DUAS (tom/Camelot e andamento); legenda recolhível. As partes são ESTIMATIVAS pela forma de onda.
- Strings novas em 6 idiomas. Compilação só no CI; nada testado em aparelho.

## 3.7.177 (pedido de 18/12 09:32: menu, mapeamento e ondas)
- Barra de abas (AppRoot.kt `FitTabs` + `LocalTabScale`): mede os rótulos já traduzidos e encolhe letra/folga até 70% para caberem todas sem rolar (celular deitado e tablet em pé); só rola se mesmo assim não couber.
- Mapeamento MIDI (MidiHub): o assistente agora pede o mesmo controle do outro deck logo em seguida (`pairOrder`: volume A → volume B); no ENSINAR de um controle só, a tela mostra "Próximo provável: <mesmo controle do outro deck>" com ENSINAR AGORA / AGORA NÃO (`suggest`, `acceptSuggest`, `dismissSuggest`). Nada é automático: o app só sugere.
- Ondas: 3 desenhos novos (6 NEON com halo, 7 REFLEXO, 8 AGULHAS; `waveType` agora 0..8, coerceIn nas prefs/backup) e troca rápida: tocar e segurar (550 ms) em qualquer onda abre `WaveStyleDialog` (reusa `WavePanel` dos Ajustes: desenho, cor, altura). Na mesa deitada o toque longo não pula a música.
- Strings novas em 6 idiomas. Compilação só no CI; nada testado em aparelho (o visual das ondas novas precisa de olho humano).

## 3.7.176 (correção de compilação da 3.7.175)
O CI da 3.7.175 não compilou: (1) trecho duplicado/quebrado em SettingsScreen.kt (LatencyPanel) por edição minha; (2) `app.djfusion.BuildConfig` dentro do AppViewModel não resolve porque o parâmetro `app` esconde o pacote — agora `import app.djfusion.BuildConfig`; (3) o passo de testes nativos falhou no g++ do GitHub (`-Wmismatched-new-delete` do test_realtime) — adicionado `-Wno-mismatched-new-delete` em run_ci.sh (o passo é não bloqueante). Lição: a edição por script em SettingsScreen deve ser conferida lendo o trecho; só o CI compila.

## 3.7.175 (pedido de 18/12 05:09: lista de melhorias "Faça isso")
Feito (tudo local, enviado de uma vez junto com a correção do teste da 3.7.174):
- APK da loja só arm64: `app/build.gradle.kts` usa `abiFilters` só `arm64-v8a` quando a variável `DJ_ARM64_ONLY=1` (já ligada em `publicar-play.yml`); o teste no emulador continua com x86_64. Ganho esperado ~23 MB (medir no .aab).
- Backup automático do Google (só configurações): `allowBackup=true`, `res/xml/backup_rules.xml` (Android ≤ 11) e `data_extraction_rules.xml` (12+) incluem APENAS as prefs output, set, controle, autodj, jog, aparencia, macros, fx_presets, midi, perfis, i18n. Fora: banco da biblioteca, playlists, prefs ligadas a faixas (tom por música, grade travada, andamento, pastas) e a licença. A política de privacidade precisa citar isso (ver docs/RELATORIO_DE_FALHAS_E_LOJA.md).
- Atraso do som nos AJUSTES › SOM: `AudioHost::outputLatencyMs()` (Oboe `calculateLatencyMillis`) → `NativeEngine.nativeOutputLatencyMs` → `vm.measureLatency()`. É estimativa do Android, NÃO é medição de ponta a ponta; o texto diz isso.
- AUTO DJ: MONTAR NOITE (`AutoDj.buildNight`: enche a fila com `nightLength()` músicas seguindo `MixRules.nightArc`, escolhendo a que melhor combina com a anterior por `pairFit` + energia, evita mesmo artista seguido, ignora bloqueadas); BLOQUEAR (`setBlocked`/`toggleBlockPlaying`/`unblockAll`, pref `autodj.blocked`, filtro em `rank()`; também em EDITAR EM LOTE na biblioteca); RESUMO DA NOITE (`nightLog` preenchido antes de cada `mix()`, `nightSummaryText`, `vm.exportNightSummary` salva `resumo_noite_*.txt` em Documentos).
- Tutorial da primeira abertura (`TutorialDialog` em AppRoot.kt): só aparece na versão da loja (`LICENSE_ENFORCED`) para não atrapalhar o E2E; botão VER O TUTORIAL nos Ajustes. Strings novas em 6 idiomas.
- Testes nativos no GitHub: `tests/native/run_ci.sh` (motor, callback sem alocação, threads TSan, conversor de taxa) roda num passo novo do e2e.yml com `continue-on-error` (não trava o APK; o resumo "RESUMO nativo" aparece no log). `test_engine.cpp`/`test_realtime.cpp` atualizados (SPLIT CUE etc.); `test_dsp.cpp` continua com 16 expectativas antigas (pads de fábrica, stems, fase) e NÃO roda no CI até ser revisado.
Não feito (e por quê): validação de licença em servidor + Play Integrity (precisa de backend/Google Cloud do dono; só guia); mapa de EQ/filtro/volume da Party Mix Live e caixas da controladora sem som (precisam de fotos do monitor MIDI e testes do dono); velocidade dos stems (não medida); traduzir mensagens dinâmicas; layout de tablet (precisa do aparelho); dividir o AppViewModel (refatoração arriscada); relatório de falhas na nuvem (Firebase exige projeto do dono; o Play Console já mostra falhas/ANR das versões publicadas).
Compilação só acontece no CI (sem Android SDK aqui). Nada testado em aparelho.

## 3.7.174 (só teste)
O CI da 3.7.173 deu falhas=1: o passo E2E "12 modos e perfis de energia" exigia ENERGY_PROFILES.size == 11 (agora são 12 com NOITE PROFISSIONAL). O app estava certo, o teste estava desatualizado; corrigido para 12 e último == "NOITE PROFISSIONAL". Lição: ao mudar listas fixas (perfis, modos), procurar o tamanho no E2ETest antes de enviar. Ainda NÃO enviado: vai junto com o próximo envio.

## 3.7.173 (pedido de 17/12 21:06: ordem do AUTO DJ errada, mixagens rápidas, set sem estrutura, setas de tempo no crossfader)
Causa achada em `AutoDj.rank()`: a nota era média simples dos critérios, então tom que choca (Camelot) ou andamento sem nada em comum ainda davam nota alta se energia/andamento ou tom fossem bons. Agora `MixRules.keyGate`/`bpmGate` multiplicam a nota (choque de tom até ×0,3; sem andamento comum ×0,4). Também: `pickFromSet` (o set do HARMONIZAR só é seguido enquanto a troca for boa; olha até 6 à frente), `lookAheadPick` (planejador nativo de feixe sobre as 24 melhores, vale se até 12 pontos abaixo da 1ª), nova curva de energia NOITE PROFISSIONAL (índice 11 em ENERGY_PROFILES; aquece→sobe→pico→fecha; tamanho = limite de músicas, minutos/4, ou 16; migração única de LIVRE para ela, prefs `pro_arc_v1`), setas ◀ ▶ ao lado do crossfader (DJ LIVE) com duração da mixagem por tempo (AUTO, 8, 15, 20, 30, 45, 60 s → `MixRules.beatsForSeconds`, 4 a 128 batidas; vale por cima das batidas marcadas; as proteções de batida incerta continuam limitando).
Testes novos em MixRulesTest (rodam no CI como testes unitários). Nada compilado localmente nem testado em aparelho; a qualidade da escolha só se confirma ouvindo um set no aparelho.
HARMONIZAR: depois da ordem gulosa roda um refino (tira cada faixa e a põe no lugar de menor custo, até 3 voltas, só para 4 a 80 faixas; `Harmonizer.refine`, nunca pior que a gulosa; teste `refinoDoSetNuncaPioraEMantemATodasAsFaixas`).
Não feito: usar o planejador nativo no HARMONIZAR; "montar a noite inteira" já em fila com arco de energia; bloquear música no AUTO DJ.

## 3.7.172 (pedido de 17/12 18:49-18:50: lista de engenharia de áudio, "junte tudo e mande de uma vez")
Feito: SPLIT CUE (botão no mixer; `Engine::setSplitCue`, esquerdo = pré-escuta mono, direito = som geral mono; teste nativo `testSplitCue` em /tmp/ntest, não está em tests/ do repositório); TRAVAR GRADE por música (EDITAR GRADE > GRADE; guarda ids em prefs `grade_travada`, entra no backup; bloqueia nudge, 1 AQUI, BPM ±, ×2/÷2, trechos, TAP, arrasto); TRAVAR PRÓXIMA no AUTO DJ (`nextLocked`: ignora `replaceWith`/alternativas até a próxima entrar); análise antecipada (`vm.analyzeSoon` para a fila do AUTO DJ + `analyzeMissing` ordena a fila primeiro); fallback: se a controladora MIDI desconectar com música tocando, o AUTO DJ assume (opção na tela CONTROLADORA, ligada por padrão; `MidiHub.onControllerLost`); mapa MIDI exportado em JSON (`exportMapJson`), a importação aceita JSON e o texto antigo.
Já existia (não refeito): medidor de fase (`PhaseMeter` no mixer), PHASE no "pronto para entrar", MIX FONE (balanço cue/master), loops/ROLL/hot cues 1-8, loop de emergência, fila editável, monitor MIDI, cache de stems, tom manual.
Não feito de propósito: trocar time-stretch por Bungee, Demucs no lugar do Spleeter, qm-dsp/Superpowered (sem como medir qualidade sem aparelho; risco de mudar grades já acertadas).
Compilação não verificada localmente (sem SDK): conferir no CI. Nada testado em aparelho.

## 3.7.171 (pedido de 17/12 18:40: fazer o que faltou)
Feito: aba ONDAS (duas ondas empilhadas no mesmo zoom, com as batidas de um deck projetadas no outro); visão geral com faixa colorida das partes (intro/verso/refrão/drop...) e marca laranja do ponto de saída sugerido; botão MARCAR durante a gravação (salva `<set>_marcas.txt`); EDITAR EM LOTE na biblioteca (gênero, andamento ×2/÷2, reanalisar) sobre a lista que está aparecendo.
Já existia: partes da música (INTRO/VERSO/BREAK/BUILDUP/REFRÃO/SAÍDA/DROP) na onda rolante via `TrackShape.sections` (estimativa pela forma de onda).
Relógio do deck agora mostra rótulo (TOCADO/FALTA/TOTAL/FIM/COMPASSO/FRASE) antes do valor; aviso "batida incerta" reescrito deixando claro que não é falha.
Sobra: presets de efeitos só P1-P3 sem nome; edição em lote não muda tom à mão (só reanalisa).
Compilação não verificada localmente (sem SDK): conferir no CI.
