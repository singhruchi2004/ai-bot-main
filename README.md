# 💎 Gemma AI Chatbot with Ollama

Ek completely **FREE** aur **Open Source** AI chatbot jo Ollama aur Google Gemma models use karta hai. Streamlit ke saath beautiful UI!

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-FF4B4B.svg)
![Ollama](https://img.shields.io/badge/Ollama-Latest-000000.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- 🤖 **Multiple AI Models** - Gemma, Llama, Mistral, aur bahut saare
- 💬 **Real-time Chat** - Fast aur responsive
- ⚙️ **Customizable Settings** - Temperature, tokens, system prompts
- 📊 **Chat Statistics** - Message tracking
- 🎨 **Beautiful Dark UI** - Eye-friendly interface
- 🔒 **100% Private** - Sab kuch local, no data collection
- 💾 **Lightweight** - Minimal dependencies
- ⚡ **Fast Performance** - Optimized for speed

## 📋 Requirements

- Python 3.8 ya usse upar
- Ollama installed
- 4GB+ RAM (2B model ke liye)
- 8GB+ RAM (9B model ke liye)

## 🚀 Installation

### Step 1: Ollama Install Karo

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
- Download from: https://ollama.ai/download

### Step 2: Repository Clone Karo
```bash
git clone https://github.com/yourusername/gemma-chatbot.git
cd gemma-chatbot
```

### Step 3: Python Dependencies Install Karo
```bash
pip install -r requirements.txt
```

### Step 4: Ollama Model Download Karo

**Gemma Models (Recommended):**
```bash
# Fast & Lightweight (2GB)
ollama pull gemma2:2b

# Balanced Performance (5.4GB)
ollama pull gemma2:9b

# Best Quality (16GB)
ollama pull gemma2:27b
```

**Other Popular Models:**
```bash
ollama pull llama3.1      # Meta's Llama
ollama pull mistral       # Mistral AI
ollama pull phi3          # Microsoft Phi
ollama pull codellama     # Code generation
ollama pull qwen2.5       # Alibaba Qwen
```

### Step 5: Ollama Server Start Karo
```bash




ollama serve
```

*(Yeh command ek alag terminal window mein running rehni chahiye)*

### Step 6: Chatbot Run Karo
```bash
streamlit run gemma_chatbot.py
```

Browser mein automatically `http://localhost:8501` open hoga!

## 📖 Usage

### Basic Chat
1. App open karo
2. Message type karo
3. Enter press karo
4. AI response milega!

### Settings Customize Karo

**Sidebar mein ye settings change kar sakte ho:**

- **Model Selection** - Kaunsa AI model use karna hai
- **Temperature** (0.0 - 2.0) - Response creativity
  - `0.0` = Very focused, deterministic
  - `0.7` = Balanced (default)
  - `2.0` = Very creative, random
- **Max Tokens** - Response length limit
- **Top P** - Nucleus sampling
- **Repeat Penalty** - Repetition reduce karne ke liye
- **System Prompt** - AI ka behavior define karo

### Example System Prompts

**Coding Assistant:**
```
You are an expert programmer. Provide clean, well-commented code with explanations.
```

**Creative Writer:**
```
You are a creative storyteller. Write engaging, imaginative content with vivid descriptions.
```

**Teacher:**
```
You are a patient teacher. Explain concepts clearly with examples and step-by-step guidance.
```

**Hindi Support:**
```
You are a helpful assistant. Respond in Hindi (Hinglish) when the user speaks in Hindi.
```

## 🎯 Available Models Comparison

| Model | Size | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| gemma2:2b | 2GB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐ | Quick responses |
| gemma2:9b | 5.4GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Balanced usage |
| gemma2:27b | 16GB | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Best quality |
| llama3.1 | 4.7GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | General chat |
| mistral | 4.1GB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Fast & smart |
| codellama | 3.8GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Coding tasks |
| phi3 | 2.3GB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐ | Lightweight |

## 🛠️ Troubleshooting

### Issue: "Connection refused" error

**Solution:**
```bash
# Ollama server start karo
ollama serve
```

### Issue: Model not found

**Solution:**
```bash
# Model download karo
ollama pull gemma2:2b

# Available models check karo
ollama list
```

### Issue: Slow responses

**Solution:**
- Smaller model use karo (gemma2:2b)
- Max tokens reduce karo
- Temperature kam karo

### Issue: Out of memory

**Solution:**
- Lighter model use karo
- Other applications band karo
- System restart karo

## 📁 Project Structure
```
gemma-chatbot/
│
├── gemma_chatbot.py      # Main application file
├── requirements.txt      # Python dependencies
├── README.md            # Ye file
└── .gitignore           # Git ignore rules
```

## 🔧 Configuration

### Environment Variables (Optional)
```bash
# Custom Ollama host
export OLLAMA_HOST=http://localhost:11434

# GPU usage (if available)
export OLLAMA_GPU=1
```

## 💡 Tips & Tricks

1. **Fast Responses**: `gemma2:2b` use karo
2. **Best Quality**: `gemma2:27b` use karo
3. **Coding Help**: `codellama` model select karo
4. **Creative Writing**: Temperature 1.2-1.5 set karo
5. **Factual Answers**: Temperature 0.3-0.5 set karo
6. **Long Conversations**: Chat clear karte raho memory save karne ke liye

## 🌟 Advanced Features

### Custom Model Fine-tuning
```bash
# Apna custom model create karo
ollama create mymodel -f Modelfile
```

### Multiple Instances

Different ports par multiple chatbots run kar sakte ho:
```bash
streamlit run gemma_chatbot.py --server.port 8502
```

## 🤝 Contributing

Contributions welcome hai! Agar aapko koi bug mile ya feature add karna ho:

1. Fork karo repository
2. Feature branch banao (`git checkout -b feature/AmazingFeature`)
3. Changes commit karo (`git commit -m 'Add some AmazingFeature'`)
4. Branch push karo (`git push origin feature/AmazingFeature`)
5. Pull Request open karo

## 📝 License

MIT License - feel free to use, modify, and distribute!

## 🙏 Acknowledgments

- **Google** - Gemma models ke liye
- **Ollama** - Easy model deployment ke liye
- **Streamlit** - Beautiful UI framework ke liye
- **Open Source Community** - Sab kuch possible banane ke liye!

## 📞 Support

Issues ya questions ke liye:
- GitHub Issues: [Create an issue](https://github.com/yourusername/gemma-chatbot/issues)
- Email: your.email@example.com

## 🚀 Future Plans

- [ ] Chat history save karna (JSON/Database)
- [ ] File upload support (PDF, DOCX)
- [ ] Voice input/output
- [ ] Multi-language support
- [ ] Chat export feature
- [ ] Model comparison mode
- [ ] API endpoint creation
- [ ] Docker support



---

**Made with ❤️ by Priyanshu Verma**

**Enjoy chatting with AI! 💎🤖**