from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from recomendador.embeddings import EmbeddingModel
from recomendador import database as db
from recomendador.recomendacao import recommend_by_item, recommend_by_user
from recomendador.database import init_auto_products
import json
import os

# inicializar produtos automaticamente
init_auto_products()

# Criação da instância do app
app = Flask(__name__)
CORS(app)  # Permite HTML acessando API sem bloqueio

# Modelo de embeddings
model = EmbeddingModel()

# ------------------------------------------------
#                   SAÚDE
# ------------------------------------------------
@app.route("/api")
def home():
    return {"status": "API online"}

# ------------------------------------------------
#                PRODUTOS
# ------------------------------------------------

# Produtos em destaque (para o index.html)
@app.route("/api/products/featured")
def featured_products():
    products = db.list_products()
    return jsonify(products[:8])  # Limitar para evitar travar o browser

# Obter 1 produto
@app.route("/api/products/<int:pid>")
def get_product(pid):
    product = db.get_product(pid)
    if not product:
        return jsonify({"error": "Produto não encontrado"}), 404
    return jsonify(product)

# Criar produto (API + geração de embedding)
@app.route("/api/products/add", methods=["POST"])
def add_product():
    payload = request.json
    name = payload.get("name")
    description = payload.get("description", "")
    category = payload.get("category", "")
    tags = payload.get("tags", [])

    if not name:
        return {"error": "Nome é obrigatório"}, 400

    text = f"{name}. {description}. Categoria: {category}. Tags: {', '.join(tags)}"
    embedding = model.encode_single(text).tolist()

    new_id = db.add_product(name, description, category, tags, embedding)
    return {"id": new_id, "status": "Produto criado"}

# Listar todos os produtos (para testes)
@app.route("/produtos")
def list_produtos():
    return jsonify(db.list_products())

# ------------------------------------------------
#          RECOMENDAÇÃO POR USUÁRIO
# ------------------------------------------------
@app.route("/api/recommendations/<int:user_id>")
def user_recommendations(user_id):
    user_purchases = db.get_purchases(user_id)

    # Nunca comprou → recomenda populares
    if not user_purchases:
        all_products = db.list_products()
        return jsonify({
            "message": "Sem histórico, recomendando produtos populares",
            "recommendations": all_products[:6]
        })

    # Última compra → recomendação baseada no último item
    last_product_id = user_purchases[-1]

    rec_ids = recommend_by_item(last_product_id)

    recommended_products = [
        db.get_product(pid) for pid in rec_ids
        if db.get_product(pid)
    ]

    return jsonify({
        "message": f"Recomendações baseadas no produto {last_product_id}",
        "recommendations": recommended_products
    })

# ------------------------------------------------
#         RECOMENDAÇÃO POR ITEM (para cards)
# ------------------------------------------------
@app.route("/api/recommend/item/<int:item_id>")
def recommend_item_route(item_id):
    rec_ids = recommend_by_item(item_id)

    recommended_products = [
        db.get_product(pid) for pid in rec_ids
        if db.get_product(pid)
    ]

    return jsonify({"recommendations": recommended_products})

# ------------------------------------------------
#                 FINALIZAR COMPRA
# ------------------------------------------------

# ⚠ Sua database não tinha essa função
# → Implementei ela aqui no app.py para armazenamento simples
orders = []  # Armazenamento simples em memória

@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.json

    cart_items = data.get("items", [])
    total = data.get("total", 0)

    if not cart_items:
        return {"error": "Carrinho vazio"}, 400

    new_order = {
        "id": len(orders) + 1,
        "items": cart_items,
        "total": total
    }

    orders.append(new_order)

    return jsonify({
        "status": "OK",
        "order_id": new_order["id"]
    })

@app.route("/acessorios")
def page_acessorios():
    with open("data/acessorios.json", encoding="utf-8") as f:
        acessorios = json.load(f)
    return render_template("acessorios.html", acessorios=acessorios)

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")
@app.route("/cartas")
def cartas():
    return render_template("cartas.html")
# ------------------------------------------------
#                     PÁGINA PRINCIPAL
# ------------------------------------------------
@app.route("/")
def site():
    # Pega os produtos em destaque da base de dados
    destaques = db.get_destaques()  # Função que pega os destaques do JSON
    print(destaques) 
    # Renderiza o template e passa os destaques para o HTML
    return render_template("index.html", destaques=destaques)



 # Não há 'destaques' ou 'recommendations' definidos aqui

# ------------------------------------------------
#                     RUN
# ------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)  # Rodando o Flask em modo debug
