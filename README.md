# 🔍 Mini Motor de Busca Semântico

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Motor de busca semântico aplicado a notícias econômicas brasileiras.
Desenvolvido como desafio técnico para demonstrar limpeza de dados textuais,
geração de embeddings e busca por similaridade semântica.

---

## Estrutura do projeto

```
motor-busca-semantico/
├── dados/
│   ├── noticias_brutas.json
│   ├── dados_limpos.json
│   ├── embeddings.npy
│   └── ids.npy
├── limpeza.py
├── embeddings.py
├── busca.py
├── requirements.txt
└── README.md
```

---

## Como rodar

### Pré-requisitos
- Python 3.10+
- Git

### Instalação

```bash
git clone https://github.com/rothbard212/Mini-Motor-de-Busca-Semantico.git
cd C:\Users\Jefferson\PycharmProjects\DesafioTécnico
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Execução

```bash
# Etapa 1 — Limpeza dos dados
python limpeza.py

# Etapa 2 — Geração de embeddings (baixa o modelo na 1ª vez ~120MB)
python embeddings.py

# Etapa 3 — Motor de busca semântico
python busca.py
```

---

## Decisões técnicas

### Etapa 1 — Limpeza de texto

As seguintes sujeiras foram tratadas no campo `texto`:

- **Tags HTML** — removidas via BeautifulSoup com parser `html.parser`
- **Entidades HTML** — decodificadas via `html.unescape()` (`&eacute;` → `é`, `&ccedil;` → `ç`, etc.)
- **Timestamps embutidos** — removidos via regex (padrões: `Publicado em: DD/MM/YYYY às HHhMM`, `DD/MM/YYYY — Descrição`, datas soltas)
- **URLs residuais** — removidas via regex por não agregarem valor semântico ao conteúdo
- **Quebras de linha múltiplas** — normalizadas para uma única quebra
- **Espaços excessivos** — normalizados via regex `\s+`
- **Caso extremo** — item 18 ("Nota curta", texto: "Selic.") removido por conteúdo insuficiente para gerar embedding representativo

**Limitação conhecida:** artefatos de espaçamento oriundos do HTML original podem permanecer pontualmente (ex: "o ar arrefecimento"). Esses casos não comprometem a qualidade da busca semântica.

---

### Etapa 2 — Modelo de embeddings

Modelo escolhido: `paraphrase-multilingual-MiniLM-L12-v2`

| Critério | Detalhe |
|---|---|
| Idioma | Suporta 50+ idiomas incluindo português nativamente |
| Tamanho | ~120MB — leve e rápido |
| Velocidade | Eficiente sem necessidade de GPU |
| Qualidade | Alta performance em similaridade semântica |

Alternativas consideradas e descartadas:

- `paraphrase-multilingual-mpnet-base-v2` — mais preciso porém ~400MB e mais lento, desnecessário para 19 notícias
- `bert-base-portuguese-cased` — apenas português, mais complexo de usar para similaridade semântica

---

### Etapa 3 — Busca semântica

- O embedding da query é gerado com o mesmo modelo da Etapa 2
- A similaridade de cosseno é calculada entre a query e todos os vetores do corpus via `sklearn.metrics.pairwise.cosine_similarity`
- Os resultados são ordenados por score decrescente
- Retorna os top-3 por padrão (configurável via parâmetro `top_k`)

---

## Avaliação dos resultados

| Query | #1 Retornado | #2 Retornado | #3 Retornado |
|---|---|---|---|
| "mudanças na taxa de juros" | Copom mantém Selic ✅ | Crédito total ✅ | Selic recua a 9% ✅ |
| "mercado de trabalho e desemprego" | Desemprego juvenil ✅ | Taxa desemprego 7,9% ✅ | Setor de serviços ⚠️ |
| "inflação e preços ao consumidor" | IPA desacelera ✅ | Selic recua a 9% ✅ | Confiança consumidor ✅ |

### Análise

**"mudanças na taxa de juros"** — todos os resultados são altamente relevantes. O modelo associou
corretamente "taxa de juros" a "Selic" e "Copom" sem a palavra exata, demonstrando
compreensão semântica do vocabulário econômico brasileiro.

**"mercado de trabalho e desemprego"** — os dois primeiros resultados são precisos. O terceiro
(setor de serviços) tem relação indireta, pois serviços são o maior empregador do país,
indicando que o modelo capturou essa conexão contextual.

**"inflação e preços ao consumidor"** — todos os resultados são relevantes. O modelo conectou
inflação a política monetária (Selic) e comportamento do consumidor, mostrando entendimento
do ecossistema econômico.

### Conclusão

O motor busca por **significado**, não por palavra exata. Isso valida a abordagem de
embeddings multilíngues para o domínio econômico em português.