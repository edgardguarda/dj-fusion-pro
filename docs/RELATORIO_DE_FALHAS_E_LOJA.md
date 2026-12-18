# Relatório de falhas, licença forte e política de privacidade (guia)

## 1. Relatório de falhas automático
- **Já existe, sem código novo:** depois de publicado, o Google Play Console mostra falhas e travamentos (Android vitals › Falhas e ANRs) de quem aceita compartilhar dados de uso. É grátis.
- **Dentro do app:** o app guarda o último erro (`ErrorLog`) e o RELATÓRIO DE DIAGNÓSTICO (aba CONTROLADORA) copia tudo para você mandar.
- **Firebase Crashlytics (opcional):** exige criar um projeto no console do Firebase, baixar `google-services.json` e ligar o plugin; coleta de dados precisa de aceite do usuário e entra na política de privacidade. Não foi ligado porque depende do seu projeto e não dá para testar aqui.

## 2. Licença mais forte (servidor + Play Integrity)
O app valida a assinatura da compra no próprio aparelho; em aparelho com root isso pode ser burlado. Para endurecer: (1) servidor seu que recebe o token de compra e confirma na API do Google Play Developer; (2) Play Integrity API para saber se o app e o aparelho são autênticos. Os dois precisam de um servidor e de um projeto no Google Cloud seus. Posso escrever o código do app quando existir o endereço do servidor.

## 3. Política de privacidade (Play Console)
Citar: (a) backup automático do Google guarda só as configurações do app (aparência, AUTO DJ, mapas MIDI, efeitos, perfis, idioma), nunca as músicas nem a biblioteca; (b) compra de assinatura pelo Google Play; (c) se ligar Crashlytics, os dados de falha enviados. Peça revisão de advogado.
