import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from recomendador.database import (
    get_all_embeddings_and_ids,
    get_product,
    list_products,
    get_purchases
)


# ------------------------------------------------------------
# Similaridade por cosseno
# ------------------------------------------------------------
def _cosine(a, b):
    """
    Calcula similaridade de cosseno entre um vetor (a)
    e uma matriz de vetores (b).
    """
    a = np.array(a, dtype=float).reshape(1, -1)
    b = np.array(b, dtype=float)

    if b.shape[0] == 0:
        return np.array([])

    sims = cosine_similarity(a, b)[0]
    return sims


# ------------------------------------------------------------
# Recomendação baseada em item
# ------------------------------------------------------------
def recommend_by_item(product_id: int, top_n: int = 5):
    ids, embs = get_all_embeddings_and_ids()

    if product_id not in ids:
        return []

    # índice do produto
    idx_map = {pid: i for i, pid in enumerate(ids)}
    target_idx = idx_map[product_id]
    target_emb = embs[target_idx]

    # calcular similaridades
    embs_array = np.array(embs)
    sims = _cosine(target_emb, embs_array)

    # lista (id, similaridade), remove ele mesmo
    pairs = [
        (ids[i], float(sims[i]))
        for i in range(len(ids))
        if ids[i] != product_id
    ]

    pairs.sort(key=lambda x: x[1], reverse=True)
    top = pairs[:top_n]

    # retorna produtos
    return [get_product(pid) for pid, _ in top]


# ------------------------------------------------------------
# Recomendação baseada no histórico do usuário
# ------------------------------------------------------------
def recommend_by_user(user_id: int, top_n: int = 6):
    """
    Usa o último item comprado como base.
    Se o usuário nunca comprou → recomenda os primeiros produtos.
    """
    purchases = get_purchases(user_id)

    if not purchases:
        return list_products()[:top_n]  # fallback inicial

    # último produto comprado
    last_purchase = purchases[-1]["product_id"]

    return recommend_by_item(last_purchase, top_n)


# ------------------------------------------------------------
# Função principal chamada pelo app.py
# ------------------------------------------------------------
def recomendar_produtos(product_id: int, user_id: int = None, top_n: int = 6):
    """
    Essa é a função que o app.py vai chamar.
    Combina recomendação por item e por usuário.
    """
    # Se tiver usuário logado → usar recomendação personalizada
    if user_id is not None:
        return recommend_by_user(user_id, top_n)

    # Caso geral (produto visualizado)
    return recommend_by_item(product_id, top_n)
