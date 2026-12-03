#!/usr/bin/env python3
"""Exporta figuras embutidas no Colab original para graficos/.

Execute da raiz do repositório: python graficos/exportar_graficos_notebook.py --overwrite
As figuras das questões 1, 2 e 20 são gráficos explicativos feitos com valores
da avaliação; a questão 5 combina esses dados com uma saída do notebook. As
demais são extraídas dos PNGs já armazenados no notebook original. As células
de código e as métricas do Colab não são alteradas.
"""
from __future__ import annotations
import argparse
import base64
import json
from io import BytesIO
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb"
STATIC = ROOT / "material_av03_complementar" / "03_graficos"
OUT = ROOT / "graficos"

# filename -> notebook output cell indices; multiple cells are combined side by side.
MAP = {
    "fig_03_01_distribuicoes_eda.png": [30],
    "fig_04_01_outliers_escalas.png": [42],
    "fig_06_01_regressao_petala.png": [62],
    "fig_07_01_fronteira_logistica.png": [68],
    "fig_08_01_arvore_decisao.png": [80],
    "fig_09_01_importancia_rf.png": [86],
    "fig_10_01_margens_svm.png": [92],
    "fig_11_01_matriz_confusao_roc.png": [100, 104],
    "fig_12_01_curvas_aprendizado.png": [114],
    "fig_13_01_regularizacao_overfit.png": [118],
    "fig_14_01_kmeans_clusters.png": [134],
    "fig_15_01_cotovelo_silhueta.png": [140],
    "fig_16_01_dendrograma_dbscan.png": [154],
    "fig_17_01_pca_tsne.png": [158, 162],
    "fig_18_01_interpretabilidade_pdp.png": [174],
    "fig_19_01_confianca_erros.png": [186],
}
STATIC_MAP = {
    "fig_01_01_fundamentos_acuracia.png": "grafico-questao-01.png",
    "fig_02_01_canvas_metas.png": "grafico-questao-02.png",
    "fig_20_01_canvas_metas_teste.png": "grafico-questao-20.png",
}
COMPOSITE_STATIC_MAP = {
    "fig_05_01_divisao_pipeline.png": ("grafico-questao-05.png", [50]),
}


def png_outputs(cell: dict) -> list[Image.Image]:
    images = []
    for output in cell.get("outputs", []):
        data = output.get("data", {})
        encoded = data.get("image/png")
        if encoded:
            if isinstance(encoded, list):
                encoded = "".join(encoded)
            image = Image.open(BytesIO(base64.b64decode(encoded)))
            image.load()
            images.append(image.convert("RGB"))
    return images


def combine(images: list[Image.Image]) -> Image.Image:
    if len(images) == 1:
        return images[0]
    # Preserve the original pixels/aspect ratio; only scale down overly wide
    # figures to make a readable two-panel composite.
    panel_width = 900
    panels = []
    for image in images:
        if image.width > panel_width:
            height = round(image.height * panel_width / image.width)
            image = image.resize((panel_width, height), Image.Resampling.LANCZOS)
        panels.append(image)
    height = max(im.height for im in panels)
    canvas = Image.new("RGB", (sum(im.width for im in panels), height), "white")
    x = 0
    for image in panels:
        canvas.paste(image, (x, (height - image.height) // 2))
        x += image.width
    return canvas


def main() -> None:
    if not NOTEBOOK.exists():
        raise FileNotFoundError(f"Notebook original não encontrado: {NOTEBOOK}")
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--overwrite", action="store_true", help="substitui explicitamente as imagens já exportadas")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    targets = list(MAP) + list(STATIC_MAP) + list(COMPOSITE_STATIC_MAP)
    existing = [name for name in targets if (OUT / name).exists()]
    if existing and not args.overwrite:
        raise FileExistsError("Para não sobrescrever figuras existentes, interrompi: " + ", ".join(existing))
    for filename, cell_ids in MAP.items():
        extracted = []
        for cell_id in cell_ids:
            extracted.extend(png_outputs(notebook["cells"][cell_id]))
        if not extracted:
            raise ValueError(f"Não encontrei saída image/png para as células {cell_ids}: {filename}")
        combine(extracted).save(OUT / filename, format="PNG", optimize=True)
    for filename, source_name in STATIC_MAP.items():
        source = STATIC / source_name
        if not source.exists():
            raise FileNotFoundError(f"Gráfico estático de apoio ausente: {source}")
        (OUT / filename).write_bytes(source.read_bytes())
    for filename, (source_name, cell_ids) in COMPOSITE_STATIC_MAP.items():
        source = STATIC / source_name
        if not source.exists():
            raise FileNotFoundError(f"Gráfico estático de apoio ausente: {source}")
        images = [Image.open(source).convert("RGB")]
        for cell_id in cell_ids:
            images.extend(png_outputs(notebook["cells"][cell_id]))
        combine(images).save(OUT / filename, format="PNG", optimize=True)
    print(f"Exportadas {len(targets)} figuras para {OUT}")

if __name__ == "__main__":
    main()
