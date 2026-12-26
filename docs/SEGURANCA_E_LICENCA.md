# Segurança, teste de 5 dias e proteção jurídica (rascunho para o dono)

> Este documento é um guia técnico e de ideias, **não é parecer jurídico**. Antes de publicar, mostre o texto de
> privacidade e os avisos do app a um advogado (de preferência com experiência em LGPD e direito do consumidor).

## 1. Realidade sobre "ninguém consegue piratear"
Nenhum app Android é à prova de pirataria. O objetivo é **subir o custo** para quem quer quebrar, de modo que
quase ninguém tente, e **não depender só do celular** para decidir quem pagou.

## 2. Teste de 5 dias: três caminhos (do mais simples ao mais forte)

| Caminho | Como funciona | Prós | Contras |
|---|---|---|---|
| **A. Assinatura com teste grátis (Google Play)** | App gratuito para baixar; assinatura (mensal/anual) com **oferta de teste grátis de 5 dias** criada no Play Console. O Google cobra e controla o teste. | Não precisa de servidor. O teste é do Google: não adianta mudar a data do celular. Cancelamento e reembolso tratados pela loja. | É assinatura (cobrança recorrente), não compra única de R$ 39,90. |
| **B. Compra única + teste controlado por servidor** | App gratuito + produto "Desbloquear" (compra única). Os 5 dias são contados num servidor (ex.: Firebase) ligado ao aparelho/conta, validado com **Play Integrity**. | Mantém a compra única. Mudar a data do celular não adianta. | Precisa de um servidor pequeno (custo baixo) e manutenção. |
| **C. Só local (não recomendo)** | O app guarda a data da primeira abertura e bloqueia depois de 5 dias. | Simples. | Qualquer um apaga os dados do app ou muda a data e ganha mais 5 dias. Serve só como aviso, não como proteção. |

**Recomendação:** começar pelo **caminho A** (mais simples e seguro) ou, se quiser compra única, **B**.
Em ambos, a decisão "liberado ou bloqueado" deve vir de **verificação no servidor** (token de compra do Google Play,
checado com a API do Google Play Developer), nunca só de uma variável dentro do app.

## 3. Medidas técnicas para dificultar cópia e quebra
1. **Play App Signing** ligado e **trocar a chave de assinatura** (a chave atual, `assinatura-edgard.p12`, e a senha
   estão no repositório; trate-as como **vazadas** e nunca torne o repositório público).
2. **Play Integrity API**: o app pede um "atestado" de que está instalado pela Play Store, sem modificação e em aparelho
   genuíno; o servidor confere antes de liberar o recurso pago.
3. **R8/ofuscação** (o APK final já é gerado em release com R8). Manter ligado.
4. **Nada de segredos no app**: nenhuma chave de API, senha ou token dentro do APK ou do repositório.
5. **Verificação de assinatura em tempo de execução**: o app confere se a assinatura do APK é a sua; se não for (APK
   adulterado), entra em modo limitado.
6. **Funções "premium" ligadas ao servidor**: por exemplo, o modelo de IA dos stems ou a liberação de recursos só
   depois da verificação. (Hoje o modelo vem dentro do APK; se quiser proteger, ele pode voltar a ser baixado só
   por quem pagou.)
7. **Detecção básica de root/depurador/emulador** só para registrar e reduzir risco, sem bloquear usuários honestos.
8. **Monitorar** avaliações e relatórios de falha (Play Console › Android vitals).

## 4. Textos e documentos que a Play Store exige
- **Política de privacidade** (página pública, link no Play Console). Base: o app não tem conta, anúncios nem
  rastreadores; músicas, gravações e ajustes ficam no aparelho; permissões: áudio/arquivos (importar músicas),
  microfone (só se ligar a entrada MIC), USB/MIDI (controladoras), internet (atualização e downloads opcionais).
  Informar contato (e-mail do dono) e como apagar os dados.
- **Formulário "Segurança dos dados"** do Play Console: declarar que não coleta dados (se continuar assim) ou o que
  passar a coletar (por exemplo, se o servidor do teste guardar um identificador do aparelho).
- **Classificação de conteúdo** e **público-alvo** (não direcionar a crianças).
- **Termos de uso** curtos (pode reutilizar os "AVISOS IMPORTANTES" de Ajustes › Sobre).
- **Direitos autorais**: o app não fornece músicas; o usuário responde pelo que importa e toca (aviso já incluído).

## 5. O que o app já mostra para proteger o autor
Ajustes › Sobre › **AVISOS IMPORTANTES**: compatibilidade (não garante todas as controladoras; mapeamento próprio
possível), audição, direitos autorais, uso ao vivo ("como está", limitação de responsabilidade nos limites da lei e
sem retirar direitos do consumidor), stems por IA, efeitos visuais (luz piscando) e privacidade.
Esses textos precisam de **revisão de advogado** (a limitação de responsabilidade, em especial, é limitada pelo
Código de Defesa do Consumidor).

## 6. Próximos passos sugeridos
1. Decidir entre caminhos A e B.
2. Criar o produto/assinatura no Play Console (conta de desenvolvedor).
3. Implementar a biblioteca Google Play Billing no app e a verificação no servidor (posso fazer a parte do app;
   o produto e as chaves de acesso precisam ser criados por você no Play Console).
4. Trocar a chave de assinatura e ativar o Play App Signing.
5. Fazer teste fechado com DJs antes de publicar.
