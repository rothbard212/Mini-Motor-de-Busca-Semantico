import json
import numpy as np
from sentence_transformers import SentenceTransformer

def carregar_dados(caminho):
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    return dados

def gerar_embeddings(dados, modelo):
    textos = [noticia['texto'] for noticia in dados]
    embeddings = modelo.encode(textos, show_progress_bar=True)
    return embeddings

def salvar_embeddings(embeddings, ids, caminho):
    np.save(caminho, embeddings)
    np.save(caminho.replace('embeddings', 'ids'), ids)

if __name__ == '__main__':
    modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
    dados = carregar_dados('dados/dados_limpos.json')
    embeddings = gerar_embeddings(dados, modelo)
    ids = [noticia['id'] for noticia in dados]
    salvar_embeddings(embeddings, ids, 'dados/embeddings.npy')
    print(f"Embeddings gerados: {embeddings.shape}")