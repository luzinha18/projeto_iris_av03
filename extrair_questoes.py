import os
import json

# Script auxiliar para popular automaticamente as questões a partir do seu notebook .ipynb
def extrair_questoes_do_notebook(caminho_ipynb="notebook_av03_completo.ipynb"):
    if not os.path.exists(caminho_ipynb):
        print(f"Coloque o arquivo '{caminho_ipynb}' nesta pasta e execute novamente.")
        return
    with open(caminho_ipynb, "r", encoding="utf-8") as f:
        nb = json.load(f)
    
    for cell in nb.get("cells", []):
        if cell.get("cell_type") == "markdown":
            texto = "".join(cell.get("source", []))
            for num in range(1, 21):
                if texto.strip().startswith(f"### Questão {num}"):
                    num_fmt = f"{num:02d}"
                    ant = f"[⬅️ Anterior: Q{num-1:02d}](./questao_{num-1:02d}.md) | " if num > 1 else ""
                    prox = f" | [Próxima: Q{num+1:02d} ➡️](./questao_{num+1:02d}.md)" if num < 20 else ""
                    nav = f"{ant}[🏠 Início AV03](../README.md) | [📑 Índice](./README.md){prox}"
                    
                    conteudo_md = f"# Avaliação AV03 — Aula {num:02d}\n\n{nav}\n\n---\n\n{texto}\n\n---\n\n{nav}\n"
                    with open(f"questoes/questao_{num_fmt}.md", "w", encoding="utf-8") as out:
                        out.write(conteudo_md)
                    print(f"Atualizado: questoes/questao_{num_fmt}.md")

if __name__ == "__main__":
    extrair_questoes_do_notebook()
