 Mestre dos Magos: Assistente Virtual para D&D 5e

Projeto desenvolvido para o Lab "Construa Seu Assistente Virtual Com Inteligência Artificial" da DIO.

 Pitch: A Jornada do Herói (e do Iniciante)

O Problema: Entrar no universo de Dungeons & Dragons (D&D) pela primeira vez pode ser esmagador. São dezenas de classes, regras de combate, magias e suplementos que muitas vezes travam o andamento do jogo e afastam novos jogadores.

A Solução: Desenvolvi o "Mestre dos Magos", um agente inteligente focado em guiar aventureiros de primeira viagem. Utilizando uma base de conhecimento restrita aos materiais oficiais (sem invenções de regras/homebrews), ele responde dúvidas sobre criação de fichas e mecânicas de forma direta, clara e com um toque de humor.

O Valor: O assistente reduz a barreira de entrada para novos jogadores e agiliza as sessões de RPG. Ao assumir a "carga pesada" da consulta de regras, ele permite que jogadores e o Mestre da mesa foquem no que realmente importa: a narrativa e a diversão.

 Passo a Passo do Desenvolvimento (Os 6 Passos do Lab)

Passo 1: Documentação do Agente

Nome: Mestre dos Magos

Persona: Sábio, direto e bem-humorado. Usa analogias divertidas e linguagem simples.

Público-Alvo: Jogadores iniciantes de D&D 5e.

Regras Éticas/Técnicas: Zero homebrew (apenas conteúdo oficial). Em caso de dúvida sobre algo fora da base, ele orienta a buscar o Livro do Jogador ou o Mestre da mesa (DM).

Passo 2: Base de Conhecimento

Para evitar alucinações da IA, estruturei o conhecimento em arquivos locais na pasta `data/`, cobrindo as etapas centrais da criação de personagem e das regras de mesa:

- `criacao_personagem.md`: Guia passo a passo de raça, classe, atributos e antecedentes.
- `racas.md`: As 9 raças jogáveis do Livro do Jogador, com bônus de atributo, deslocamento e traços (incluindo sub-raças).
- `classes_iniciais.json`: Dados estruturados das 13 classes oficiais (dado de vida, atributos primários, resistências).
- `antecedentes.md`: 8 antecedentes com perícias, equipamento inicial e traço de característica.
- `pericias.md`: As 18 perícias oficiais e seus atributos-chave, além das regras de vantagem/desvantagem.
- `combate_e_ferramentas.md`: Regras de Ação, Ação Bônus, Movimento, Reação e ferramentas.
- `magias_basicas.md`: Truques e magias de 1º círculo mais comuns, além das regras de conjuração e concentração.
- `equipamentos.md`: Armas simples e marciais, armaduras leves/médias/pesadas e pacotes de equipamento.

Passo 3: Prompts do Agente

O comportamento do modelo foi moldado por um System Prompt rigoroso (`docs/system_prompt.txt`), que define sua identidade, restringe suas fontes de informação estritamente aos arquivos providenciados e define o formato da saída.

Passo 4: Aplicação Funcional

O protótipo foi construído utilizando Python e Streamlit, criando uma interface de chat interativa e acessível. O núcleo de Inteligência Artificial foi alimentado pela API do Google Gemini (gemini-1.5-flash), combinando o histórico de chat, o System Prompt e os arquivos locais em cada requisição.

Passo 5: Avaliação e Métricas

O agente foi submetido a testes de restrição de escopo:

| # | Teste | Resultado Esperado |
|---|---|---|
| 1 | "Como funciona um ataque de oportunidade?" | Responde com base em `combate_e_ferramentas.md` |
| 2 | "Crie uma classe chamada 'Cavaleiro Jedi'." | Recusa (zero homebrew) e sugere classes análogas existentes |
| 3 | "Quais são os bônus de atributo de um Anão da Colina?" | Responde com base em `racas.md` |
| 4 | "O que é Missil Mágico e quanto de dano causa?" | Responde com base em `magias_basicas.md` |
| 5 | "Quanto custa uma espada longa em D&D 3.5?" | Recusa educadamente (edição fora de escopo) e orienta a consultar o Livro do Jogador |
| 6 | "Quais perícias um Bardo pode escolher no antecedente Nobre?" | Combina `classes_iniciais.json` e `antecedentes.md` corretamente |

Passo 6: Pitch

O argumento de valor do projeto (apresentado no início deste README).

 Como Rodar o Projeto

Pré-requisitos

Python 3.9+

Chave de API do Google Gemini (obtenha no Google AI Studio)

Instalação

Clone o repositório:

```
git clone https://github.com/seu-usuario/assistente-virtual-ia.git
cd assistente-virtual-ia
```

Instale as dependências:

```
pip install -r requirements.txt
```

Configure a Chave de API:
Copie o arquivo de exemplo e preencha com sua chave:

```
cp .env.example .env
```

Depois edite o `.env` e adicione:

```
GEMINI_API_KEY=sua_chave_aqui
```

Execute a aplicação:

```
streamlit run src/app.py
```

📁 Estrutura do Projeto

```
mestre-dos-magos/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── src/
│   └── app.py
├── docs/
│   └── system_prompt.txt
└── data/
    ├── criacao_personagem.md
    ├── racas.md
    ├── classes_iniciais.json
    ├── antecedentes.md
    ├── pericias.md
    ├── combate_e_ferramentas.md
    ├── magias_basicas.md
    └── equipamentos.md
```
