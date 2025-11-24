import json
import os
from typing import Dict, Any, List

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
PRODUTOS_FILE = os.path.join(DATA_DIR, "produtos.json")
COMPRAS_FILE = os.path.join(DATA_DIR, "compras.json")
PEDIDOS_FILE = os.path.join(DATA_DIR, "pedidos.json")  # NOVO

# Criar diretórios e arquivos iniciais se não existirem
os.makedirs(DATA_DIR, exist_ok=True)

# Criar arquivos iniciais, caso não existam
if not os.path.exists(PRODUTOS_FILE):
    with open(PRODUTOS_FILE, "w", encoding="utf-8") as f:
        json.dump({"next_id": 1, "products": {}, "destaques": {}}, f, ensure_ascii=False, indent=2)

if not os.path.exists(COMPRAS_FILE):
    with open(COMPRAS_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)

if not os.path.exists(PEDIDOS_FILE):
    with open(PEDIDOS_FILE, "w", encoding="utf-8") as f:
        json.dump({"next_order_id": 1, "orders": []}, f, indent=2, ensure_ascii=False)


# Funções para leitura e escrita dos arquivos JSON
def _read_produtos():
    with open(PRODUTOS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_produtos(data):
    with open(PRODUTOS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _read_compras():
    with open(COMPRAS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_compras(data):
    with open(COMPRAS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _read_pedidos():
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_pedidos(data):
    with open(PEDIDOS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# --------------------------------------------------------------------
# Funções para manipulação de produtos
# --------------------------------------------------------------------

def add_product(name, description, category, tags, embedding):
    data = _read_produtos()
    pid = data["next_id"]

    data["products"][str(pid)] = {
        "id": pid,
        "name": name,
        "description": description,
        "category": category,
        "tags": tags,
        "embedding": embedding,
        "price": 49.90,
        "type": category,
        "image_url": None,
        "image": "default.png"  # Agora está correto
    }

    data["next_id"] += 1
    _write_produtos(data)
    return pid


def get_product(product_id: int):
    data = _read_produtos()
    return data["products"].get(str(product_id))


def list_products():
    data = _read_produtos()
    return list(data["products"].values())


# --------------------------------------------------------------------
# Funções para compras (para recomendações)
# --------------------------------------------------------------------

def add_purchase(user_id: int, product_id: int):
    compras = _read_compras()
    compras.append({"user_id": user_id, "product_id": product_id})
    _write_compras(compras)


def get_purchases(user_id: int) -> List[Dict[str, int]]:
    compras = _read_compras()
    return [c for c in compras if c["user_id"] == user_id]


# --------------------------------------------------------------------
# Funções para pedidos (Checkout)
# --------------------------------------------------------------------

def save_order(items, total):
    data = _read_pedidos()
    order_id = data["next_order_id"]

    new_order = {
        "order_id": order_id,
        "items": items,
        "total": total
    }

    data["orders"].append(new_order)
    data["next_order_id"] += 1

    _write_pedidos(data)

    return order_id
# Dentro de database.py
def get_all_embeddings_and_ids():
    # Lê o arquivo produtos.json
    data = _read_produtos()
    products = data["products"].values()

    ids = []
    embs = []

    # Extraímos os IDs e embeddings dos produtos
    for p in products:
        ids.append(p["id"])
        embs.append(p["embedding"])

    return ids, embs


# --------------------------------------------------------------------
# Função para pegar produtos em destaque
# --------------------------------------------------------------------

def get_destaques():
    data = _read_produtos()  # Lê o arquivo JSON
    destaques = data.get("destaques", {})  # Obtém os produtos em destaque
    return destaques


    for destaque_id, destaque_info in destaques.items():
        # Usamos o id do destaque para pegar o produto de 'products'
        product_id = str(destaque_info['id'])
        if product_id in products:
            destaque_produtos[destaque_id] = products[product_id]  # Adiciona o produto em destaque

    return destaque_produtos


# --------------------------------------------------------------------
# Função para inicializar produtos automaticamente
# --------------------------------------------------------------------

def init_auto_products():
    data = _read_produtos()

    # Verificar se 'products' não existe, então inicializar com um valor padrão
    if "products" not in data:
        data["products"] = {}

    # Se já tem produtos, não recria
    if len(data["products"]) > 0:
        return

    produtos_padrao = [
        ("Charizard VMAX", "Uma carta rara e poderosa.", "Fire", ["charizard", "fire"], "charizard.png"),
        ("Umbreon EX", "Carta sombria muito procurada.", "Dark", ["umbreon", "dark"], "umbreon.png"),
        ("Mewtwo GX", "Psíquico lendário.", "Psychic", ["mewtwo"], "mewtwo.png"),
    ]

    for nome, desc, cat, tags, img in produtos_padrao:
        pid = data["next_id"]
        data["products"][str(pid)] = {
            "id": pid,
            "name": nome,
            "description": desc,
            "category": cat,
            "tags": tags,
            "embedding": [0.0, 0.0, 0.0],  # placeholder
            "price": 49.90,
            "type": cat,
            "image": img
        }
        data["next_id"] += 1

    _write_produtos(data)
