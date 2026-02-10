import streamlit as st
import ollama
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Gemma AI Chatbot",
    page_icon="💎",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #2b313e;
        border-left: 4px solid #4CAF50;
    }
    .assistant-message {
        background-color: #1e2127;
        border-left: 4px solid #FF6B6B;
    }
    .message-header {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .timestamp {
        font-size: 0.75rem;
        color: #888;
        margin-left: auto;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_model" not in st.session_state:
    st.session_state.selected_model = "gemma2:2b"

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Model selection
    gemma_models = [
        "gemma2:2b",
        "gemma2:9b",
        "gemma2:27b",
        "llama2",
        "llama3.1",
        "mistral",
        "codellama",
        "phi3",
        "qwen2.5"
    ]
    
    st.session_state.selected_model = st.selectbox(
        "🤖 Select Model",
        gemma_models,
        index=0,
        help="Gemma models Google ki taraf se hai - fast aur efficient!"
    )
    
    st.info(f"📌 Current: **{st.session_state.selected_model}**")
    
    st.divider()
    
    # Advanced settings
    with st.expander("🎛️ Advanced Settings"):
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="0 = Focused, 2 = Creative"
        )
        
        max_tokens = st.slider(
            "Max Tokens",
            min_value=100,
            max_value=4000,
            value=2000,
            step=100
        )
        
        top_p = st.slider(
            "Top P",
            min_value=0.0,
            max_value=1.0,
            value=0.9,
            step=0.05
        )
        
        repeat_penalty = st.slider(
            "Repeat Penalty",
            min_value=0.0,
            max_value=2.0,
            value=1.1,
            step=0.1
        )
    
    st.divider()
    
    # System prompt
    with st.expander("📝 System Prompt"):
        system_prompt = st.text_area(
            "Custom System Prompt",
            value="You are a helpful AI assistant. Answer questions clearly and concisely.",
            height=100
        )
    
    st.divider()
    
    # Stats
    if len(st.session_state.messages) > 0:
        st.metric("💬 Total Messages", len(st.session_state.messages))
        user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
        st.metric("👤 User Messages", user_msgs)
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True, type="primary"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    st.markdown("""
    ### 📝 Quick Setup
```bash
    # Install Ollama
    curl -fsSL https://ollama.ai/install.sh | sh
    
    # Download Gemma
    ollama pull gemma2:2b
    
    # Start Ollama
    ollama serve
```
    
  
    """)

# Main chat interface
col1, col2 = st.columns([3, 1])
with col1:
    st.title("💎 Gemma AI Chatbot")
with col2:
    st.markdown(f"<div style='text-align: right; padding-top: 1.5rem; color: #888;'>Powered by Ollama</div>", unsafe_allow_html=True)

st.caption(f"🤖 Using: **{st.session_state.selected_model}** | Status: ✅ Ready")

# Display chat messages
chat_container = st.container()
with chat_container:
    for idx, message in enumerate(st.session_state.messages):
        css_class = "user-message" if message["role"] == "user" else "assistant-message"
        icon = "👤" if message["role"] == "user" else "💎"
        role_name = "You" if message["role"] == "user" else "Gemma"
        
        timestamp = message.get("timestamp", "")
        
        st.markdown(f"""
            <div class="chat-message {css_class}">
                <div class="message-header">
                    <span>{icon} {role_name}</span>
                    <span class="timestamp">{timestamp}</span>
                </div>
                <div>{message["content"]}</div>
            </div>
        """, unsafe_allow_html=True)

# Chat input
prompt = st.chat_input("💬 Type your message here...")

if prompt:
    # Add timestamp
    current_time = datetime.now().strftime("%H:%M")
    
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "timestamp": current_time
    })
    
    # Display user message
    st.markdown(f"""
        <div class="chat-message user-message">
            <div class="message-header">
                <span>👤 You</span>
                <span class="timestamp">{current_time}</span>
            </div>
            <div>{prompt}</div>
        </div>
    """, unsafe_allow_html=True)
    
    # Generate response
    with st.spinner("💎 Gemma is thinking..."):
        try:
            # Prepare messages for API
            api_messages = [{"role": "system", "content": system_prompt}] + [
                {"role": m["role"], "content": m["content"]} 
                for m in st.session_state.messages
            ]
            
            # Ollama API call
            response = ollama.chat(
                model=st.session_state.selected_model,
                messages=api_messages,
                options={
                    'temperature': temperature,
                    'num_predict': max_tokens,
                    'top_p': top_p,
                    'repeat_penalty': repeat_penalty,
                }
            )
            
            assistant_message = response['message']['content']
            response_time = datetime.now().strftime("%H:%M")
            
            # Add assistant message
            st.session_state.messages.append({
                "role": "assistant",
                "content": assistant_message,
                "timestamp": response_time
            })
            
            st.rerun()
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.info("💡 **Troubleshooting:**")
            st.code("""
# 1. Check if Ollama is running:
ollama serve

# 2. Check if model is downloaded:
ollama list

# 3. Download Gemma if needed:
ollama pull gemma2:2b
            """, language="bash")

# Footer
