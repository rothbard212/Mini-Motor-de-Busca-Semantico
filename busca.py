import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

def carregar_dados(caminho):
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    return dados

def carregar_embeddings(caminho_embeddings, caminho_ids):
    embeddings = np.load(caminho_embeddings)
    ids = np.load(caminho_ids)
    return embeddings, ids

def buscar(query, modelo, embeddings, ids, dados, top_k=3):
    query_vec = modelo.encode([query])

    scores = cosine_similarity(query_vec, embeddings)[0]

    indices = np.argsort(scores)[::-1][:top_k]

    resultados = []
    for posicao, idx in enumerate(indices):
        id_noticia = ids[idx]
        noticia = next(n for n in dados if n['id'] == id_noticia)
        resultados.append({
            'posicao': posicao + 1,
            'id': int(id_noticia),
            'titulo': noticia['titulo'],
            'score': float(scores[idx]),
            'trecho': noticia['texto'][:150]
        })
    return resultados

if __name__ == '__main__':
    modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
    dados = carregar_dados('dados/dados_limpos.json')
    embeddings, ids = carregar_embeddings('dados/embeddings.npy', 'dados/ids.npy')

    queries = [
        "mudanças na taxa de juros",
        "mercado de trabalho e desemprego",
        "inflação e preços ao consumidor"
    ]

    for query in queries:
        print(f"\n🔍 Query: '{query}'")
        print("=" * 60)
        resultados = buscar(query, modelo, embeddings, ids, dados)
        for resultado in resultados:
            print(f"#{resultado['posicao']} | Score: {resultado['score']:.4f}")
            print(f"Título: {resultado['titulo']}")
            print(f"Trecho: {resultado['trecho']}...")
            print("---")