# Agenda Salão da Ju — base do APK

Código-fonte do aplicativo Android (APK) da agenda simples de manicure do Salão da Ju.
A versão web (iPhone) fica no repositório `agendasimples` e usa o mesmo `app/assets/index.html`.

## Estrutura
- `app/assets/index.html` — o aplicativo inteiro (HTML/CSS/JS, dados em localStorage)
- `app/src/com/wv/agendasalaodaju/MainActivity.java` — WebView Android (JavaScript + DOM storage, links externos abrem fora do app, backup com seletor de arquivos)
- `app/AndroidManifest.xml` — pacote `com.wv.agendasalaodaju`, minSdk 24, targetSdk 34
- `app/res/` — cores e adaptive icon (os PNGs dos ícones são gerados a partir da logo, ver abaixo)
- `build.sh` — compilação manual com aapt2 + javac + d8 + zipalign + apksigner
- `gerar-icones.py` — gera os ícones a partir de `logo.png` (coloque a logo do Salão da Ju na raiz com esse nome)

## Como compilar
Requer JDK 17 e Android SDK (platform 34 + build-tools 34). Ajuste os caminhos
`JAVA_HOME`, `BT` e `AJAR` no início do `build.sh` para a sua máquina, gere os
ícones com `python3 gerar-icones.py` e rode `bash build.sh`.
O APK é assinado com chave de debug (instalação por sideload).

## Dados
Os agendamentos ficam no aparelho (localStorage do WebView) e persistem ao
fechar/abrir o app. Botões de exportar/importar backup em JSON no rodapé.
