import ollama
import streamlit as st

# -----------------------------
# Default Settings
# -----------------------------
DEFAULT_MODEL = "llama3.2:1b"

# -----------------------------
# Function to Generate Response
# -----------------------------
def generate_response(model: str, prompt: str, temperature: float) -> str:
    response = ollama.generate(
        model=model,
        prompt=prompt,
        options={"temperature": temperature},
    )
    return response["response"]


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Ollama AI Assistant",
    page_icon="🤖",
    layout="centered",
)

# -----------------------------
# Header
# -----------------------------
st.title("🤖 Ollama AI Assistant")
st.caption("Generate AI responses locally using Ollama.")

st.info(
    "💡 Enter a prompt, choose your model and temperature, then click **Generate Response**."
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.header("⚙️ Model Settings")

    model = st.text_input(
        "Model",
        value=DEFAULT_MODEL
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Lower values = more factual.\nHigher values = more creative."
    )

    st.markdown("---")

    st.subheader("🌡 Temperature Guide")

    st.write("""
**0.0 – 0.3**
- Very accurate
- Best for coding and facts

**0.4 – 0.7**
- Balanced
- Best for everyday use

**0.8 – 1.0**
- Creative
- Best for stories and brainstorming
""")

# -----------------------------
# Prompt Section
# -----------------------------
st.subheader("📝 Prompt")

prompt = st.text_area(
    "What would you like to ask?",
    placeholder="Example: Explain Kubernetes in simple words...",
    height=180,
)

st.caption(f"Characters: {len(prompt)}")

# -----------------------------
# Example Prompts
# -----------------------------
with st.expander("💡 Example Prompts"):

    st.markdown("""
- Explain Machine Learning in simple words.
- Write a Python function to reverse a string.
- Tell me a funny joke.
- Summarize the importance of cybersecurity.
- Explain Docker vs Kubernetes.
- Give me interview questions on Python.
""")

# -----------------------------
# Generate Button
# -----------------------------
generate = st.button(
    "🚀 Generate Response",
    type="primary",
    use_container_width=True,
)

# -----------------------------
# Generate Output
# -----------------------------
if generate:

    if not prompt.strip():

        st.warning("⚠️ Please enter a prompt before generating.")

    else:

        with st.spinner("🤖 Thinking..."):

            try:

                answer = generate_response(
                    model.strip(),
                    prompt.strip(),
                    temperature,
                )

            except Exception as error:

                st.error(f"❌ Ollama Error:\n\n{error}")

            else:

                st.success("✅ Response generated successfully!")

                st.subheader("📄 Response")

                with st.container(border=True):

                    st.write(answer)

                st.markdown("---")

                st.subheader("📊 Response Statistics")

                words = len(answer.split())
                characters = len(answer)

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("Words", words)
                col2.metric("Characters", characters)
                col3.metric("Temperature", temperature)
                col4.metric("Model", model)