# Talentos com tier

Gerenciador dos talentos de personagem com tier (e, quando tiver os dados, os do elemento): o que já foi feito, o que falta e quantas moedas faltam de cada Pokémon.

- Abra `index.html` no navegador. O progresso fica salvo só no navegador.
- Os sprites das moedas são recortados dos prints em `prints/` (posições em `prints/celulas.json`).
- Para mudar talentos, nomes ou o inventário inicial: edite `template.html` (`ARVORES`, `NOME`, `INICIAL`) e rode `python talentos/gerar.py`, que reescreve o `index.html`.
- Nomes com "?" foram identificados pelo desenho e podem estar errados.
