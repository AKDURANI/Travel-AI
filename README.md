# 🌍 AI Trip Planner

> An intelligent travel planning agent powered by LangGraph and multiple AI services to create comprehensive, personalized trip itineraries.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.51+-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-yellow.svg)](https://langchain.com/)

## ✨ Features

- **AI-Powered Planning**: Uses LLM (Groq/OpenAI) to generate intelligent travel recommendations
- **Multi-Source Data**: Integrates Google Places, Tavily Search, and OpenWeatherMap APIs
- **Comprehensive Itineraries**: Provides day-by-day plans with attractions, restaurants, and activities
- **Cost Breakdown**: Automatic expense calculation and daily budget estimation
- **Weather Integration**: Real-time weather forecasts for your destination
- **Currency Conversion**: Built-in currency converter for international trips
- **Dual-Plan Generation**: Creates both tourist-friendly and off-beat location recommendations
- **Modern UI**: Clean, responsive Streamlit interface with custom styling

## 🏗️ Architecture

The application follows a clean, modular architecture:

```
AI Trip Planner
├── Frontend (Streamlit) ──► Backend (FastAPI) ──► TravelAgent (LangGraph)
│                                                         │
│                                                         ├──► LLM (Groq/OpenAI)
│                                                         │
│                                                         └──► Tools
│                                                               ├── Places (Google/Tavily)
│                                                               ├── Weather (OpenWeather)
│                                                               ├── Currency (ExchangeRate)
│                                                               └── Calculator
```

## 📋 Prerequisites

- **Python**: 3.10 or higher
- **Package Manager**: `pip` or `uv`
- **API Keys**: See [Configuration](#-configuration)

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone <repository-url>
cd AI_Trip_Planner

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Linux/Mac)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file in the project root:

```ini
# LLM Provider (choose one)
GROQ_API_KEY="your_groq_api_key_here"
# OPENAI_API_KEY="your_openai_api_key_here"

# Services
GPLACES_API_KEY="your_google_places_key"
OPENWEATHERMAP_API_KEY="your_openweathermap_key"
EXCHANGE_RATE_API_KEY="your_exchange_rate_key"
TAVILY_API_KEY="your_tavily_key"
```

**Get Your API Keys:**
- [Groq API](https://console.groq.com/keys) - Free tier available
- [Google Places API](https://console.cloud.google.com/apis/credentials) - Enable "Places API (New)"
- [OpenWeatherMap](https://home.openweathermap.org/api_keys) - Free tier available
- [Exchange Rate API](https://www.exchangerate-api.com/) - Free tier available
- [Tavily API](https://app.tavily.com/home) - Free tier available

### 3. Run the Application

**Terminal 1 - Backend:**
```bash
uvicorn src.api.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
streamlit run app/streamlit_app.py
```

**Access:**
- **Frontend**: http://localhost:8501
- **Backend API Docs**: http://localhost:8000/docs

## 📖 Usage

1. Open http://localhost:8501 in your browser
2. Enter your travel query (e.g., "Plan a 5-day trip to Paris")
3. Wait for the AI agent to gather information and generate your itinerary
4. Review your personalized travel plan with:
   - Day-by-day itinerary
   - Hotel recommendations with prices
   - Restaurants and dining options
   - Activities and attractions
   - Transportation options
   - Cost breakdown and daily budget
   - Weather forecast

## 📁 Project Structure

```
AI_Trip_Planner/
├── src/                      # Backend source code
│   ├── api/                  # FastAPI application
│   │   └── main.py          # API entry point
│   ├── core/                 # Core business logic
│   │   ├── agent/           # LangGraph agent
│   │   └── models/          # LLM provider
│   ├── services/            # External API integrations
│   │   ├── places/          # Google Places & Tavily
│   │   ├── weather/         # OpenWeatherMap
│   │   ├── currency/        # Currency conversion
│   │   └── calculator/      # Expense calculator
│   ├── tools/               # LangChain tools
│   ├── config/              # Configuration management
│   └── prompts/             # System prompts
├── app/                     # Frontend application
│   └── streamlit_app.py     # Streamlit UI
├── .env                     # Environment variables (create this)
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🛠️ Technologies

### Backend
- **FastAPI**: High-performance async API framework
- **LangGraph**: Agent workflow orchestration
- **LangChain**: LLM integration and tool management
- **Pydantic**: Data validation

### Frontend
- **Streamlit**: Interactive web application

### AI/ML
- **Groq**: Fast LLM inference (default)
- **OpenAI**: Alternative LLM provider
- **LangChain Community**: Tool integrations

### External APIs
- **Google Places API**: Location and POI data
- **Tavily Search**: Fallback search engine
- **OpenWeatherMap**: Weather forecasts
- **ExchangeRate API**: Currency conversion

## ⚙️ Configuration

### Model Selection

Edit `src/config/config.yaml` to change the LLM model:

```yaml
llm:
  groq:
    provider: "groq"
    model_name: "llama-3.3-70b-versatile"  # Default
```

### System Prompt

Customize the agent's behavior in `src/prompts/system_prompts.py`

## 🧪 Development

### Running Tests
```bash
# Add your test command here
pytest
```

### Code Quality
```bash
# Format code
black src/ app/

# Lint
flake8 src/ app/
```

## 📝 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example API Request

```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Plan a 3-day trip to Tokyo"}'
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) and [LangGraph](https://langchain-ai.github.io/langgraph/)
- Powered by [Groq](https://groq.com/) for fast LLM inference
- UI powered by [Streamlit](https://streamlit.io/)

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: [your-email@example.com]

---

**Made with ❤️ using Agentic AI**
