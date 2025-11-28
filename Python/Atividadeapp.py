from flask import Flask, jsonify, request

app = Flask(__name__)

produtos = [
    {
        'id': 1,
        'eletronico': 'Apple Watch',
        'preco': 2.399
    },
    {
        'id': 2,
        'eletronico': 'AirPods Pro',
        'preco': 2.499
    },
    {
        'id': 3,
        'eletronico': 'iMac',
        'preco': 11.999
    },
    {
        'id': 4,
        'eletronico': 'Apple iPad',
        'preco': 3.499
    }
]
# Rota para retornar todos os usuários
@app.route('/produtos', methods=['GET'])
def consultar_produtos():
    return jsonify(produtos)   

# Rota para consultar usuário por ID
@app.route('/produtos/<int:id>', methods=['GET'])
def consultar_por_id(id):
    for produto in produtos:
        if produto.get('id') == id:
            return jsonify(produto)

# Rota para cadastrar novo usuário
@app.route('/produtos', methods=['POST'])
def cadastrar_produto():
    novo_produto = request.get_json()
    produtos.append(novo_produto)
    return jsonify(produtos)

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar_por_id(id):
    atualizar_produto = request.get_json()
    for indice, produto in enumerate(produtos):
        if produto.get('id') == id:
            produtos[indice].update(atualizar_produto)
            return jsonify(produtos[indice]) 
        
@app.route('/produtos/<int:id>', methods=['DELETE'])
def excluir_produto_por_id(id):
    for indice, produto in enumerate(produtos):
        if produto.get('id') == id:
            del produtos [indice]
            return jsonify(produtos)
        
        
app.run(port=8080,host='localhost',debug=True)