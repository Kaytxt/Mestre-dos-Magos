import streamlit as st
import time
import os
from openai import OpenAI
from dotenv import load_dotenv


_env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
load_dotenv(dotenv_path=_env_path)

try:
    api_key = st.secrets.get("OPENAI_API_KEY")
except Exception:
    api_key = None

if not api_key:
    api_key = os.environ.get("OPENAI_API_KEY")

st.set_page_config(
    page_title="Mestre dos Magos - D&D",
    page_icon="🧙‍♂️",
    layout="centered"
)


if api_key:
    client = OpenAI(api_key=api_key)
    chosen_model_name = "gpt-4o-mini" 
else:
    st.error("⚠️ Chave de API da OpenAI não encontrada! Por favor, configure a OPENAI_API_KEY no arquivo .env.")
    st.stop()


@st.cache_data
def load_file_content(filepath: str) -> str:
    """Lê o conteúdo de um arquivo de texto e retorna como string."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"[Erro: Arquivo {filepath} não encontrado.]"
    except Exception as e:
        return f"[Erro ao ler {filepath}: {e}]"

@st.cache_data
def load_all_context() -> str:
    """Carrega o prompt de sistema e toda a base de conhecimento."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    system_prompt = load_file_content(os.path.join(base_dir, "docs", "system_prompt.txt"))
    
    personagem_data = load_file_content(os.path.join(base_dir, "data", "criacao_personagem.md"))
    combate_data = load_file_content(os.path.join(base_dir, "data", "combate_e_ferramentas.md"))
    classes_data = load_file_content(os.path.join(base_dir, "data", "classes_iniciais.json"))
    racas_data = load_file_content(os.path.join(base_dir, "data", "racas.md"))
    antecedentes_data = load_file_content(os.path.join(base_dir, "data", "antecedentes.md"))
    pericias_data = load_file_content(os.path.join(base_dir, "data", "pericias.md"))
    magias_data = load_file_content(os.path.join(base_dir, "data", "magias_basicas.md"))
    equipamentos_data = load_file_content(os.path.join(base_dir, "data", "equipamentos.md"))
    
    context = f"""
{system_prompt}

### BASE DE CONHECIMENTO DISPONÍVEL ###

--- DADOS: CRIAÇÃO DE PERSONAGEM ---
{personagem_data}

--- DADOS: RAÇAS ---
{racas_data}

--- DADOS: CLASSES INICIAIS (JSON) ---
{classes_data}

--- DADOS: ANTECEDENTES ---
{antecedentes_data}

--- DADOS: PERÍCIAS ---
{pericias_data}

--- DADOS: COMBATE E FERRAMENTAS ---
{combate_data}

--- DADOS: MAGIAS BÁSICAS ---
{magias_data}

--- DADOS: EQUIPAMENTOS (ARMAS E ARMADURAS) ---
{equipamentos_data}
"""
    return context


st.title("🧙‍♂️ Mestre dos Magos (D&D 5e)")
st.caption(f"Seu guia oficial para criação de fichas, regras e mecânicas de combate. Zero Homebrew! (Usando: {chosen_model_name})")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Saudações, aventureiro! Sou o Mestre dos Magos. Role iniciativa e me diga: como posso guiar sua jornada hoje?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Pergunte sobre regras, classes ou criação de fichas..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            agent_context = load_all_context()
            

            openai_messages = [{"role": "system", "content": agent_context}]
            
            for msg in st.session_state.messages:
                openai_messages.append({"role": msg["role"], "content": msg["content"]})
            
            openai_messages.append({"role": "user", "content": prompt})
            
            response = client.chat.completions.create(
                model=chosen_model_name,
                messages=openai_messages,
                stream=True
            )
            
            for chunk in response:
                chunk_text = chunk.choices[0].delta.content
                if chunk_text is not None:
                    full_response += chunk_text
                    message_placeholder.markdown(full_response + "▌")
                    time.sleep(0.01) 
                
            message_placeholder.markdown(full_response)
            
        except Exception as e:
             full_response = f"*(Um feitiço de interferência ocorreu)* Erro ao consultar meus pergaminhos: {e}\n\n*Dica Técnica: Verifique se sua chave da OpenAI está válida e com créditos.*"
             message_placeholder.error(full_response)
             
    st.session_state.messages.append({"role": "assistant", "content": full_response})