# Intelligence Suite 🚀

**AI-Powered Developer Tools for Monitoring, API Testing, and Repository Intelligence**

Intelligence Suite transforms AI concepts into production-ready tools by integrating MCP (Model Context Protocol) servers with DataDog, Postman, and intelligent repository mapping. This project streamlines knowledge discovery, API testing, and monitoring through natural language interactions.

## 🎯 Project Overview

This hackathon project demonstrates how AI can accelerate developer productivity by:
- **DataDog Integration**: Query monitoring metrics, logs, and alerts using natural language
- **Postman Integration**: Execute and analyze API collections through conversational interfaces
- **Repository Mapping**: Understand codebases across your organization with AI-powered insights
- **RAG Implementation**: Retrieve contextual information to provide accurate, grounded responses

## 🏗️ Architecture

```
Intelligence Suite
├── MCP Servers (DataDog, Postman)
├── RAG System (Embeddings, Vector Store, Retriever)
├── Agents (Repo Mapper, Intelligence Orchestrator)
└── Utilities (API Simulator, Logger)
```

## 📁 Project Structure

```
IntelligenceSuite/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── config/                      # Configuration modules
│   ├── datadog_config.py       # DataDog settings
│   ├── postman_config.py       # Postman settings
│   └── repo_config.py          # Repository settings
├── mcp_servers/                 # MCP Server implementations
│   ├── base_server.py          # Base MCP server class
│   ├── datadog_server.py       # DataDog MCP server
│   └── postman_server.py       # Postman MCP server
├── agents/                      # Intelligent agents
│   ├── repo_mapper.py          # Repository mapping agent
│   └── intelligence_agent.py   # Main orchestration agent
├── rag/                         # RAG implementation
│   ├── embeddings.py           # Text embedding generation
│   ├── vector_store.py         # Vector database
│   └── retriever.py            # Context retrieval
├── utils/                       # Utility modules
│   ├── api_simulator.py        # Simulated API responses
│   └── logger.py               # Logging configuration
├── tests/                       # Unit tests
└── examples/                    # Example usage scripts
    ├── query_datadog.py
    ├── test_postman_api.py
    └── map_repository.py
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd IntelligenceSuite

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
```

### Configuration

Edit `.env` file with your credentials (simulated keys provided for demo):

```bash
# DataDog Configuration
DATADOG_API_KEY=simulated_datadog_key_123456
DATADOG_APP_KEY=simulated_app_key_789012

# Postman Configuration
POSTMAN_API_KEY=simulated_postman_key_abcdef

# OpenAI/LLM Configuration
OPENAI_API_KEY=your_openai_key_here
```

## 💡 Usage Examples

### Query DataDog Metrics

```python
from examples.query_datadog import query_datadog_metrics

# Natural language query
result = query_datadog_metrics("Show me CPU usage for the last hour")
print(result)
```

### Test Postman APIs

```python
from examples.test_postman_api import run_postman_collection

# Execute collection with natural language
result = run_postman_collection("Run authentication tests")
print(result)
```

### Map Repository

```python
from examples.map_repository import analyze_repository

# Understand codebase structure
insights = analyze_repository("./my-project")
print(insights)
```

## 🎯 Key Features

### 1. DataDog MCP Server
- Query metrics, logs, and traces
- Natural language to DataDog query translation
- Alert management and insights
- Simulated responses for demo purposes

### 2. Postman MCP Server
- Execute collections and requests
- Environment management
- Test result analysis
- Mock API responses

### 3. Repository Mapping Agent
- Code structure analysis
- Dependency mapping
- Documentation generation
- Knowledge graph creation

### 4. RAG System
- Semantic search across documentation
- Context-aware responses
- Vector-based retrieval
- Embedding generation and storage

## 🛠️ Technologies

- **Python 3.8+**: Core language
- **MCP Protocol**: Model Context Protocol for AI integration
- **FastAPI**: API server framework
- **ChromaDB**: Vector database for RAG
- **Sentence Transformers**: Text embeddings
- **LangChain**: LLM orchestration
- **OpenAI/Anthropic**: Large Language Models

## 📊 Hackathon Theme Alignment

**From Concept to Production**
- Demonstrates production-ready MCP server implementations
- Integrates with enterprise tools (DataDog, Postman)
- Provides immediate developer value
- Reduces operational costs and onboarding time

**AI-Powered Innovation**
- Natural language interfaces for complex tools
- Intelligent context retrieval with RAG
- Automated knowledge discovery
- Multi-agent orchestration

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/test_datadog_server.py -v
```

## 📝 Development

### Adding a New MCP Server

1. Create server file in `mcp_servers/`
2. Inherit from `BaseServer`
3. Implement required methods
4. Add configuration in `config/`
5. Update documentation

### Extending the Agent

1. Add new capabilities in `agents/`
2. Update retrieval logic in `rag/`
3. Add example usage in `examples/`

## 🤝 Contributing

This is a hackathon project! Feel free to:
- Add new MCP server integrations
- Enhance the RAG implementation
- Improve repository analysis
- Add more example queries

## 📄 License

MIT License - See LICENSE file for details

## 👥 Team

Built for the JumpCloud Hackathon

## 🎉 Acknowledgments

- MCP Protocol team for the excellent framework
- DataDog and Postman for their APIs
- The open-source AI community

---

**Note**: This project uses simulated API responses for demonstration purposes. Replace with real API keys for production use.
