# Edgard Guarda DJ Studio — instruções para o Claude (leia antes de agir)

- **Responda SEMPRE em português.** O dono é não técnico. Seja direto, honesto e sem enrolação.
- App Android de DJ (Kotlin/Compose + C++17/Oboe), applicationId `br.com.edgardguarda.djstudio`, interface em pt-BR + en/es/zh/ja/fr/it. Meta: vender na Play Store; "tudo deve funcionar com perfeição".
- Aparelhos do dono: POCO X7 Pro (Android 16) e um tablet; controladoras Numark Party Mix Live, DJ2GO2 Touch, DJ2Go.
- Branch de trabalho: `guarda-pro` (a `main` está na 3.7.142). **Nunca force push, nunca publicar no Google Play, nunca commitar segredos/assinatura, nunca apagar branches.** Commits terminam com `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` e a linha `Claude-Session: <url da sessão>`.
- Nunca invente resultado de CI nem afirme qualidade de som/desempenho sem medição. Nada foi testado em aparelho físico: diga isso.
- **LEIA `docs/CONTINUIDADE.md`** para o estado atual, como compilar/testar/entregar e o que falta.
