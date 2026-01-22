# Intelligence Suite - Quick Start Guide

Get up and running with Intelligence Suite in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- 2GB free disk space

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd IntelligenceSuite
```

### Step 2: Create Virtual Environment

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages including:
- FastAPI, Pydantic for configuration
- Sentence Transformers for embeddings
- ChromaDB for vector storage
- Rich for beautiful terminal output

## Quick Demo (No API Keys Required)

The project includes simulated API responses so you can try it immediately!

### Option 1: Run the Comprehensive Demo

```bash
python examples/intelligence_suite_demo.py
```

This will demonstrate:
- ✅ Intelligent query routing
- ✅ Multi-domain queries
- ✅ Context-aware responses with RAG
- ✅ Health monitoring

### Option 2: Interactive Mode

```bash
python main.py --interactive
```

Try asking:
- "Show me CPU usage for the last hour"
- "List all Postman collections"
- "Analyze the repository structure"

Type `help` for more commands, `quit` to exit.

### Option 3: Individual Examples

#### DataDog Integration
```bash
python examples/query_datadog.py
```

#### Postman Integration
```bash
python examples/test_postman_api.py
```

#### Repository Analysis
```bash
python examples/map_repository.py
```

## Using with Real API Keys (Optional)

### Step 1: Get API Keys

1. **DataDog**:
   - Log in to DataDog
   - Go to Organization Settings → API Keys
   - Create an API key and Application key

2. **Postman**:
   - Log in to Postman
   - Go to Account Settings → API Keys
   - Generate an API key

### Step 2: Configure Environment

Create a `.env` file in the project root:

```bash
# DataDog Configuration
DATADOG_API_KEY=your_real_datadog_api_key
DATADOG_APP_KEY=your_real_datadog_app_key

# Postman Configuration
POSTMAN_API_KEY=your_real_postman_api_key

# Disable simulation mode
USE_SIMULATED_RESPONSES=false
```

### Step 3: Run with Real APIs

```bash
python main.py --interactive
```

Now your queries will use real API data!

## Common Use Cases

### 1. Query DataDog Metrics

```bash
python main.py -q "Show me CPU usage for the last 2 hours"
```

### 2. Run Postman Tests

```bash
python main.py -q "Run the authentication API tests"
```

### 3. Analyze a Repository

```bash
python main.py -a /path/to/your/repository -e analysis.json
```

This will:
- Analyze the repository structure
- Extract functions, classes, and dependencies
- Calculate code metrics
- Export results to `analysis.json`

### 4. Multi-Domain Query

```bash
python main.py -q "Show me API metrics and test results"
```

The agent will automatically query both DataDog and Postman!

## Command Line Options

```bash
# Interactive mode (default)
python main.py

# Single query
python main.py -q "your query here"

# Analyze repository
python main.py -a /path/to/repo

# Export analysis
python main.py -a /path/to/repo -e output.json

# Run demo
python main.py --demo

# Show statistics
python main.py --stats

# Check health
python main.py --health
```

## Interactive Mode Commands

When in interactive mode, you can use:

| Command | Description |
|---------|-------------|
| `help` | Show help information |
| `stats` | Display usage statistics |
| `health` | Check system health |
| `quit` or `exit` | Exit the application |

## Example Queries by Domain

### Monitoring (DataDog)
- "Show me CPU usage for the last hour"
- "Find error logs from the API service"
- "List all active monitors"
- "What alerts are currently firing?"
- "Show memory usage trends"

### API Testing (Postman)
- "List all Postman collections"
- "Run the authentication tests"
- "Show me available environments"
- "Execute the user management API tests"
- "What are the test results?"

### Code Analysis
- "Analyze the repository structure"
- "Where is the authentication logic?"
- "Show me all functions in the codebase"
- "What are the main dependencies?"
- "Calculate code complexity metrics"

### Multi-Domain
- "Show API test results and monitor error rates"
- "What's the code structure and what are current alerts?"
- "Run tests and show metrics"

## Troubleshooting

### Issue: Import errors

**Solution**: Make sure you activated the virtual environment and installed dependencies:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Issue: ChromaDB errors

**Solution**: ChromaDB might need additional dependencies on some systems:
```bash
# On macOS
pip install chromadb --no-cache-dir

# On Linux
sudo apt-get install python3-dev
pip install chromadb
```

### Issue: Sentence Transformers download fails

**Solution**: The first run downloads the embedding model (~90MB). Ensure you have internet connection and disk space.

### Issue: "Module not found" errors

**Solution**: Run from the project root directory:
```bash
cd /path/to/IntelligenceSuite
python main.py
```

## Project Structure Quick Reference

```
IntelligenceSuite/
├── main.py                      # Main entry point
├── config/                      # Configuration modules
├── mcp_servers/                 # MCP server implementations
│   ├── datadog_server.py
│   └── postman_server.py
├── agents/                      # Intelligent agents
│   ├── intelligence_agent.py    # Main orchestrator
│   └── repo_mapper.py           # Repository analyzer
├── rag/                         # RAG system
│   ├── embeddings.py
│   ├── vector_store.py
│   └── retriever.py
├── utils/                       # Utilities
├── examples/                    # Example scripts
└── tests/                       # Unit tests
```

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_datadog_server.py -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

## Next Steps

1. **Explore Examples**: Check out the `examples/` directory for detailed usage
2. **Read Architecture**: See `ARCHITECTURE.md` for technical details
3. **Customize**: Modify configurations in `config/` directory
4. **Extend**: Add your own MCP servers or agents
5. **Integrate**: Connect to your real DataDog and Postman accounts

## Getting Help

- **Documentation**: See README.md and ARCHITECTURE.md
- **Examples**: Check examples/ directory
- **Issues**: Open an issue on GitHub
- **Logs**: Check `data/intelligence_suite.log` for detailed logs

## What's Next?

Now that you're up and running, you can:

1. **Customize Queries**: Try different natural language queries
2. **Analyze Your Code**: Point the repo mapper at your projects
3. **Add Integrations**: Extend with new MCP servers
4. **Build Dashboards**: Create custom views of your data
5. **Automate Workflows**: Script common tasks

Happy exploring! 🚀
