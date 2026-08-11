# CrewAI Imobiliária

Laboratório educacional de recomendação imobiliária multiagente com CrewAI, LangChain e ChromaDB. O projeto usa somente uma pequena base sintética gerada localmente; não representa anúncios, preços ou recomendações reais.

## Classificação

Este é um **protótipo técnico**, não um sistema produtivo. Ele demonstra composição de agentes, ferramentas CrewAI e passagem de contexto entre tarefas.

Não use as saídas para decisões imobiliárias, financeiras ou de investimento.

## Implementação

O notebook `recomendacoes_imoveis.ipynb` define cinco agentes:

1. **Corretor de imóveis** — consulta a base sintética no ChromaDB.
2. **Analista de mercado** — consulta tendências fixas de demonstração.
3. **Analista de notícias** — pode pesquisar notícias públicas via DuckDuckGo.
4. **Consultor financeiro** — organiza informações necessárias para cenários hipotéticos; não calcula crédito real.
5. **Redator** — sintetiza o contexto anterior e explicita as limitações.

As tarefas usam `Process.sequential` e possuem agentes explicitamente atribuídos.

## Dados

- `imoveis.py` gera registros fictícios com `Faker` e `random`.
- `files/imoveis.csv` contém a base sintética versionada usada pelo notebook.
- O notebook carrega os registros em uma collection ChromaDB efêmera.
- O embedding lexical é determinístico e existe somente para a demonstração; não é um modelo semântico de produção.

A collection é recriada em memória em cada sessão. Nenhum banco Chroma local precisa ser versionado.

## Stack validada estruturalmente

- Python 3.12
- CrewAI 0.102.0
- ChromaDB 0.5.23
- LangChain Community 0.3.17
- LangChain OpenAI 0.2.14
- Pandas 2.2.3
- Jupyter 1.1.1

As dependências diretas estão fixadas em `requirements.txt`; dependências transitivas são resolvidas pelo instalador.

## Instalação

```bash
git clone https://github.com/micvianna/CrewAI_imobiliaria.git
cd CrewAI_imobiliaria

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Preencha localmente:

```env
OPENAI_API_KEY=
OPENAI_MODEL=
```

Escolha em `OPENAI_MODEL` um modelo disponível na conta utilizada. O repositório não fixa nem garante a disponibilidade de um modelo externo.

## Execução

Opcionalmente, regenere a massa sintética:

```bash
python imoveis.py
```

Esse comando sobrescreve `files/imoveis.csv` com novos registros aleatórios fictícios.

Abra o notebook:

```bash
jupyter notebook recomendacoes_imoveis.ipynb
```

Execute as células em ordem. A última célula chama `crew.kickoff`, pode consumir uma API paga e pode acionar pesquisa na internet. As células anteriores permitem carregar os dados, construir as ferramentas e validar a estrutura da Crew sem executar o fluxo externo.

## Segurança

- `.env` é ignorado; `.env.example` contém somente campos vazios.
- Nenhuma chave foi versionada no estado atual ou histórico auditado.
- Bancos locais, caches, logs e checkpoints Jupyter são ignorados.
- Outputs do notebook foram removidos para não publicar respostas antigas, erros ou dados de execução.

## Histórico do `KeyError: '_type'`

A versão anterior do notebook tinha um output salvo com `KeyError: '_type'` ao abrir/criar uma collection Chroma persistida. Uma collection nova com ChromaDB 0.5.23 foi criada com sucesso durante a investigação. Como o diretório `db/` que produziu o erro antigo não foi versionado, a causa exata daquele estado persistido não pode ser reproduzida.

O notebook atual evita esse estado externo usando `EphemeralClient` e carga idempotente com `upsert`.

## Limitações conhecidas

- A execução completa depende de credencial e modelo externos e não foi declarada como aprovada.
- A busca de notícias depende de rede e de um serviço público sujeito a mudanças.
- Tendências e imóveis são sintéticos.
- O agente financeiro não consulta taxas nem sistemas de crédito.
- O projeto ainda não possui suíte de testes automatizados nem CI.
