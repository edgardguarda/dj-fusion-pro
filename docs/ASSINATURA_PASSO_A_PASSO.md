# Assinatura mensal (R$ 19,90) — o que o app já faz e o que você precisa fazer

## O que o app já faz (3.7.169)
- **Só na versão da Play Store** (feita pelo workflow "Gerar pacote para a Play Store"), o app exige assinatura ativa. As versões de teste (as do emulador/CI) **não bloqueiam**: você testa à vontade.
- Cobrança, teste grátis, renovação, cancelamento e reembolso são feitos **pela própria Google Play** (o app não vê cartão nem dados de pagamento).
- Sem assinatura: tela cheia pedindo para assinar; **a mesa para, e controladora e teclado são ignorados**.
- Com assinatura: libera. Se ficar sem internet, segue liberado por até **5 dias** desde a última verificação (selo guardado no cofre do Android, não dá para forjar editando arquivos).
- Barra cópias: confere a **assinatura digital do app** e se foi **instalado pela Play Store**. Cópia modificada/reassinada ou instalada por arquivo cai na tela "instale a versão oficial".
- Código embaralhado (R8) já estava ligado.

## Teste grátis: 3 dias, não 2
A Google Play só permite teste grátis de **no mínimo 3 dias**. Teste de 2 dias só seria possível contando o tempo dentro do app, e isso é fácil de burlar (limpar dados, reinstalar). Por isso usei o teste da Play: fica preso à conta Google (cada conta só ganha o teste uma vez) e não dá para reiniciar. Se quiser, o número é só uma configuração na Play Console.

## Passo a passo (você faz; eu não publico nada na Play Store)
1. **Conta de desenvolvedor** na Play Console (taxa única de US$ 25; pede documento) e **perfil de pagamentos** (dados fiscais).
2. **Criar o app** com o nome do pacote `br.com.edgardguarda.djstudio`. Deixe **Play App Signing** ligado (é o padrão): o Google guarda a chave de verdade do app.
3. **Criar sua chave de envio NOVA** (não use a `assinatura-edgard.p12` do repositório: ela está pública e comprometida). No seu computador, com Java instalado:
   `keytool -genkeypair -v -keystore envio.p12 -storetype PKCS12 -alias envio -keyalg RSA -keysize 4096 -validity 10000`
   Guarde o arquivo e a senha em lugar seguro (e um backup). **Nunca** coloque no GitHub como arquivo.
4. **Segredos no GitHub** (Settings › Secrets and variables › Actions): `DJ_UPLOAD_KEYSTORE_B64` (o `envio.p12` em base64), `DJ_UPLOAD_PASS`, `DJ_UPLOAD_ALIAS` (envio) e `DJ_CERT_SHA256` (deixe vazio na primeira vez).
5. **Criar a assinatura** em Monetizar › Produtos › Assinaturas: ID **`premium_mensal`** (tem que ser exatamente esse), plano base mensal com renovação automática **R$ 19,90**, e uma **oferta** "novo cliente" com **teste grátis de 3 dias**.
6. GitHub › Actions › **Gerar pacote para a Play Store** › Run workflow. Baixe o `.aab` e envie em **Teste interno**.
7. Na Play Console › Configuração › **Assinatura do app**, copie o **SHA-256 do certificado de assinatura do app** e coloque no segredo `DJ_CERT_SHA256`. Aumente a versão (novo pacote em `correcoes/`), gere de novo e envie esse `.aab`. A partir daí cópias reassinadas não abrem.
8. **Testar de verdade**: em Configuração › Testes de licença, adicione seu Gmail; instale pelo link do teste interno e faça uma compra de teste (não cobra). Teste: assinar, cancelar, abrir sem internet, desinstalar/reinstalar.
9. **Ficha da loja**: política de privacidade (modelo em `publicar/`), segurança dos dados, classificação etária, descrição que deixe claro o preço, o teste e como cancelar (a política da Google exige isso).

## Segurança — o que está feito e o que ainda não dá
- Feito: assinatura da Play, conferência da assinatura digital e da origem, selo no cofre do Android, bloqueio de mesa/controladora, código embaralhado, sem segredos dentro do app.
- Limite honesto: **sem um servidor seu**, quem tem celular com root e sabe desmontar o app ainda consegue burlar. Para endurecer de verdade: servidor pequeno que confirma a assinatura com a Google (API do Google Play Developer + avisos RTDN) e **Play Integrity API**. É o passo seguinte, depois de vender as primeiras unidades.
- **Torne o repositório privado.** O código-fonte e a chave antiga estão públicos hoje; qualquer pessoa pode copiar o app e tirar o bloqueio na própria cópia. Chave nova + repositório privado resolvem o que dá para resolver.
