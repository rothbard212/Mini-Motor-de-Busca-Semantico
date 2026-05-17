import json
import re
import html
from bs4 import BeautifulSoup

def remover_tags_html(texto):
    return BeautifulSoup(texto, 'html.parser').get_text()

def decodificar_entidades_html(texto):
    return html.unescape(texto)

def remover_timestamps(texto):
    texto = re.sub(r"Publicado em:\s*\d{2}/\d{2}/\d{4}(\s+às\s+\d{2}h\d{2})?", "", texto)
    texto = re.sub(r"\d{2}/\d{2}/\d{4}\s*[-—]\s*[^\n]*", "", texto)
    texto = re.sub(r"\d{2}/\d{2}/\d{4}", "", texto)
    texto = re.sub(r'(Fonte:\s*[^—\n]+—\s*)?(www\.\S+)', '', texto)
    return texto

def remover_quebras_multiplas(texto):
    return re.sub(r"\n{2,}", "\n", texto)

def remover_espacos_excessivos(texto):
    return re.sub(r"\s+", " ", texto).strip()

def limpar_texto(texto):
    texto = remover_tags_html(texto)
    texto = decodificar_entidades_html(texto)
    texto = remover_timestamps(texto)
    texto = remover_quebras_multiplas(texto)
    texto = remover_espacos_excessivos(texto)
    return texto

def processar_arquivo(entrada, saida):
    with open(entrada, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    for noticia in dados:
        noticia['texto'] = limpar_texto(noticia['texto'])

    dados = [n for n in dados if len(n['texto']) > 20]

    with open(saida, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    processar_arquivo('dados/noticias_brutas.json', 'dados/dados_limpos.json')