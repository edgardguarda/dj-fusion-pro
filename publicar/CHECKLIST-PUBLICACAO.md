# Checklist para publicar na Google Play (o que já está pronto e o que só você pode fazer)

Eu (Claude) NÃO publico na Play Store. Tudo abaixo que depende de conta, documento, dinheiro ou aparelho é seu.

## Já pronto no projeto
- Pacote .aab assinado pelo workflow "Gerar pacote para a Play Store" (`publicar-play.yml`), só arm64, com cobrança por assinatura e bloqueio por licença.
- Alvo Android 16 (API 36), páginas de 16 KB, código embaralhado, assinatura mensal `premium_mensal` (Play Billing 8).
- Backup só de configurações, tutorial da primeira abertura, textos em 7 idiomas.
- Política de privacidade, termos de uso (rascunho), textos da ficha, ícone 512 e imagem de destaque nesta pasta.

## Você precisa fazer (ordem)
1. Conta de desenvolvedor Play Console (US$ 25, verificação de identidade) e perfil de pagamentos (dados fiscais/bancários).
2. Criar o app: nome do pacote `br.com.edgardguarda.djstudio`, app (não jogo), gratuito com compras no app. Play App Signing ligado.
3. Gerar sua chave de envio NOVA (guia em `docs/ASSINATURA_PASSO_A_PASSO.md`, passo 3). A `assinatura-edgard.p12` do repositório está pública e NÃO pode ser usada. Guarde arquivo e senha em 2 lugares.
4. Segredos do GitHub (Settings › Secrets › Actions): `DJ_UPLOAD_KEYSTORE_B64`, `DJ_UPLOAD_PASS`, `DJ_UPLOAD_ALIAS`, `DJ_CERT_SHA256` (esse depois do passo 7).
5. Criar a assinatura `premium_mensal` com DOIS planos base: `mensal` (P1M, R$ 19,90) e `anual` (P1Y, sugestão R$ 149,00), cada um com oferta de teste grátis de 7 dias para novos clientes. O app mostra os dois sozinho, com a economia do anual. (Ver `DIVULGACAO.md`.)
6. Rodar o workflow "Gerar pacote para a Play Store", baixar o .aab e enviar em **Teste interno**.
7. Copiar o SHA-256 do certificado de assinatura do app (Play Console › Integridade do app) para `DJ_CERT_SHA256` e gerar de novo (senão o app em teste mostra "instale a versão oficial").
8. Testes de licença: adicionar seu Gmail e fazer a compra de teste (assinar, cancelar, abrir sem internet).
9. Ficha: colar os textos de `FICHA-DA-LOJA.md`, publicar a política (Google Sites grátis) e colar o link, preencher Segurança dos dados e classificação, subir ícone, destaque e capturas de tela.
10. Conta pessoal nova: teste fechado com **12 testadores por 14 dias seguidos** antes de pedir Produção.
11. Revisão de advogado dos textos legais; preencher seu e-mail de contato na política.
12. Testar no POCO X7 Pro (e no tablet) a versão da loja: som, controladoras, AUTO DJ por um set inteiro. NADA foi testado em aparelho físico até hoje.

## Limites honestos
- Licença só no aparelho: quem tem root e conhecimento ainda burla. Mais forte exige servidor + Play Integrity (`docs/RELATORIO_DE_FALHAS_E_LOJA.md`).
- Falhas na nuvem: o Play Console mostra falhas/ANR das versões publicadas.
- Não verifiquei licenças de Demucs/Bungee (não usados) e não usar qm-dsp (GPL).
