# 🏠 CrewAI Imobiliária - Sistema de Recomendação de Imóveis

Um sistema inteligente de recomendação de imóveis desenvolvido com **CrewAI** que utiliza múltiplos agentes especializados para análise, pesquisa e recomendação de propriedades com base em tendências de mercado e análise financeira.

## 🎯 Objetivo

Automatizar o processo de recomendação de imóveis através de uma equipe de agentes inteligentes que:
- Busca imóveis no banco de dados
- Analisa tendências do mercado imobiliário
- Pesquisa notícias relevantes
- Calcula opções de financiamento
- Gera relatórios detalhados com recomendações

## 🛠️ Tecnologias Utilizadas

- **[CrewAI](https://www.crewai.com/)** - Framework para orquestração de agentes IA
- **[OpenAI GPT-3.5-turbo](https://openai.com/)** - Modelo de linguagem para agentes
- **[ChromaDB](https://www.trychroma.com/)** - Banco de dados vetorial para armazenamento de imóveis
- **[Pandas](https://pandas.pydata.org/)** - Análise e manipulação de dados
- **[LangChain](https://www.langchain.com/)** - Framework para construção de ferramentas
- **[DuckDuckGo](https://duckduckgo.com/)** - Pesquisa web
- **Python 3.x** - Linguagem principal

## 📋 Estrutura do Projeto

```
CrewAI_imobiliaria/
├── imoveis.py                      # Script para gerar dados fictícios de imóveis
├── recomendacoes_imoveis.ipynb     # Notebook principal com lógica dos agentes
├── requirements.txt                # Dependências do projeto
├── files/
│   └── imoveis.csv                 # Base de dados de imóveis em CSV
├── db/
│   └── chroma.sqlite3              # Banco de dados ChromaDB persistente
└── README.md                       # Este arquivo
```

## 🤖 Agentes do Sistema

### 1. **Corretor de Imóveis** 👨‍💼
- **Objetivo**: Obter preferências do cliente e buscar imóveis compatíveis
- **Ferramentas**: CSVSearchTool, ChromaDB
- **Responsabilidades**: Busca e filtragem de propriedades

### 2. **Analista de Mercado** 📊
- **Objetivo**: Analisar tendências e dinâmica do mercado imobiliário
- **Ferramentas**: Tendência de Preços
- **Responsabilidades**: Análise de mercado e previsões

### 3. **Analista de Notícias** 📰
- **Objetivo**: Pesquisar notícias sobre o setor imobiliário
- **Ferramentas**: DuckDuckGo Search
- **Responsabilidades**: Coleta de informações de mercado

### 4. **Consultor Financeiro** 💰
- **Objetivo**: Calcular opções de financiamento e viabilidade financeira
- **Ferramentas**: Cálculos financeiros
- **Responsabilidades**: Análise de custos e financiamento

### 5. **Redator** ✍️
- **Objetivo**: Gerar relatórios finais com recomendações
- **Ferramentas**: Integração com demais agentes
- **Responsabilidades**: Síntese e comunicação

## 🚀 Como Usar

### Pré-requisitos

- Python 3.8+
- Chave de API do OpenAI
- Acesso à internet (para DuckDuckGo Search)

### Instalação

1. **Clone o repositório**
   ```bash
   git clone https://github.com/seu-usuario/CrewAI_imobiliaria.git
   cd CrewAI_imobiliaria
   ```

2. **Crie um ambiente virtual** (opcional, mas recomendado)
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # ou
   venv\Scripts\activate  # Windows
   ```

3. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente**
   
   Crie um arquivo `.env` na raiz do projeto:
   ```env
   OPENAI_API_KEY=sua_chave_aqui
   ```

### Execução

#### 1. Gerar dados de teste
```bash
python imoveis.py
```
Isso criará um arquivo `files/imoveis.csv` com 20 imóveis fictícios.

#### 2. Executar o notebook
Abra e execute o notebook `recomendacoes_imoveis.ipynb`:
```bash
jupyter notebook recomendacoes_imoveis.ipynb
```

Ou no VS Code, abra o notebook e execute as células na sequência.

## 📊 Fluxo de Funcionamento

```
1. Carregamento de Dados (CSV → ChromaDB)
                ↓
2. Inicialização dos Agentes
                ↓
3. Definição das Tasks
                ↓
4. Execução da Crew (Processo Sequencial)
                ├─ Corretor busca imóveis
                ├─ Analista pesquisa mercado
                ├─ Analista coleta notícias
                ├─ Consultor calcula financiamento
                └─ Redator gera relatório
                ↓
5. Saída: Relatório com Recomendações
```

## 🔧 Customização

### Adicionar novos agentes
Edite `recomendacoes_imoveis.ipynb` e adicione um novo agente:
```python
novo_agente = Agent(
    role="Seu Rol",
    goal="Seu Objetivo",
    backstory="Sua Descrição",
    tools=[],
    llm=llm
)
```

### Adicionar novas ferramentas
```python
def minha_ferramenta():
    """Descrição da ferramenta"""
    pass

ferramenta = Tool(
    name="Nome",
    func=minha_ferramenta,
    description="Descrição detalhada"
)
```

### Modificar dados de teste
Edite o arquivo `imoveis.py` para:
- Adicionar mais endereços
- Alterar faixa de preços
- Adicionar mais tipos de imóveis
- Aumentar número de registros

## 📦 Dependências Principais

Veja `requirements.txt` para a lista completa. Destacamos:

```
crewai>=0.x.x
chromadb>=0.5.x
pandas>=2.0.x
langchain>=0.x.x
langchain-community>=0.x.x
langchain-openai>=0.x.x
openai>=1.x.x
python-dotenv>=1.0.x
```

## 🗄️ Banco de Dados ChromaDB

O projeto utiliza ChromaDB para armazenamento persistente de imóveis:

- **Localização**: `./db/chroma.sqlite3`
- **Collection**: `imoveis`
- **Tipo**: Vector Database (índices de busca semântica)

Para resetar o banco:
```bash
rm -rf db/  # Linux/Mac
rmdir /s db  # Windows
```

## 🔐 Segurança

⚠️ **Importante**: Nunca commite sua chave da API do OpenAI!

- Use arquivo `.env` para armazenar credenciais
- Adicione `.env` ao `.gitignore`
- Configure apenas em variáveis de ambiente seguras

## 🤝 Contribuindo

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo LICENSE para detalhes.

## 👨‍💻 Autor

Desenvolvido como projeto educacional para explorar as capacidades do CrewAI e orquestração de agentes IA.

## 📚 Referências

- [Documentação CrewAI](https://docs.crewai.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [LangChain Documentation](https://python.langchain.com/)

## 💡 Ideias Futuras

- [ ] Interface web com Streamlit/FastAPI
- [ ] Integração com APIs reais de imobiliárias
- [ ] Machine Learning para previsão de preços
- [ ] Sistema de alertas para novas propriedades
- [ ] Dashboard com visualizações de dados
- [ ] Suporte a múltiplos modelos de IA
- [ ] Cache inteligente de resultados

## 🐛 Reportar Problemas

Se encontrar algum bug, abra uma [Issue](https://github.com/seu-usuario/CrewAI_imobiliaria/issues) no repositório.

---

**Desenvolvido por Micvianna com ❤️ usando CrewAI**
