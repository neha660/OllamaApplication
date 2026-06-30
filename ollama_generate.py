import ollama
import streamlit as st


DEFAULT_MODEL = "llama3.2:1b"
DEFAULT_PROMPT = "Explain Kubernetes in simple words."


def generate_response(model: str, prompt: str, temperature: float) -> str:
    response = ollama.generate(
        model=model,
        prompt=prompt,
        options={"temperature": temperature},
    )
    return response["response"]


st.set_page_config(page_title="Ollama Generator", page_icon="AI", layout="centered")

st.title("Ollama Text Generator")
st.caption("Generate responses from a local Ollama model.")

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Model", value=DEFAULT_MODEL)
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
    )

prompt = st.text_area(
    "Prompt",
    value=DEFAULT_PROMPT,
    height=140,
)

generate = st.button("Generate", type="primary", use_container_width=True)

if generate:
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Asking Ollama..."):
            try:
                answer = generate_response(model.strip(), prompt.strip(), temperature)
            except Exception as error:
                st.error(f"Ollama error: {error}")
            else:
                st.subheader("Response")
                st.write(answer)
