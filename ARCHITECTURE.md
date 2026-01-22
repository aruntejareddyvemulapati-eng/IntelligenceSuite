# Intelligence Suite - Architecture

## Overview

Intelligence Suite is an AI-powered DevOps intelligence platform that provides natural language interfaces to monitoring tools (DataDog), API testing platforms (Postman), and repository analysis. Built using the Model Context Protocol (MCP), it enables seamless integration between AI models and developer tools.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
│  • Natural Language Queries                                  │
│  • CLI Interface                                             │
│  • Interactive Mode                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  Intelligence Agent Layer                    │
│  • Query Classification                                      │
│  • Intent Recognition                                        │
│  • Multi-Domain Orchestration                               │
│  • Response Enhancement with RAG                            │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  DataDog MCP    │ │  Postman MCP    │ │  Repository     │
│     Server      │ │     Server      │ │     Mapper      │
│                 │ │                 │ │                 │
│ • Metrics       │ │ • Collections   │ │ • Code Analysis │
│ • Logs          │ │ • Test Runs     │ │ • Dependencies  │
│ • Monitors      │ │ • Environments  │ │ • Metrics       │
└─────────────────┘ └─────────────────┘ └─────────────────┘
       │                    │                     │
       ▼                    ▼                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    RAG System Layer                          │
│  • Embedding Generation (Sentence Transformers)             │
│  • Vector Store (ChromaDB)                                  │
│  • Context Retrieval                                        │
│  • Knowledge Base Management                                │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Intelligence Agent (`agents/intelligence_agent.py`)

**Purpose**: Main orchestrator that routes queries to appropriate services.

**Responsibilities**:
- Query classification (monitoring, API testing, code analysis, multi-domain)
- Routing to appropriate MCP servers
- Combining results from multiple sources
- Enhancing responses with RAG context
- Maintaining query history

**Key Methods**:
- `process_query()`: Main entry point for all queries
- `_classify_query()`: Determines query type
- `_handle_*_query()`: Domain-specific handlers
- `get_statistics()`: Usage analytics

### 2. MCP Servers

#### DataDog Server (`mcp_servers/datadog_server.py`)

**Purpose**: Interface to DataDog monitoring platform.

**Capabilities**:
- Query metrics (CPU, memory, disk, custom metrics)
- Search logs with filters
- List and manage monitors
- Retrieve events

**Query Examples**:
- "Show me CPU usage for the last hour"
- "Find error logs from the API service"
- "List all active monitors"

#### Postman Server (`mcp_servers/postman_server.py`)

**Purpose**: Interface to Postman API testing platform.

**Capabilities**:
- List collections
- Run collections/tests
- Manage environments
- Analyze test results

**Query Examples**:
- "List all Postman collections"
- "Run the authentication tests"
- "Show me available environments"

#### Base Server (`mcp_servers/base_server.py`)

**Purpose**: Abstract base class providing common MCP server functionality.

**Features**:
- Health checks
- Metadata management
- Request counting
- Error handling
- Response formatting

### 3. Repository Mapper (`agents/repo_mapper.py`)

**Purpose**: Analyze and understand code repository structure.

**Capabilities**:
- File structure scanning
- Python AST parsing
- Function and class extraction
- Dependency analysis
- Code metrics calculation
- Knowledge base building

**Features**:
- Complexity analysis
- Documentation coverage
- Dependency graphs
- Natural language querying
- Export to JSON

### 4. RAG System

#### Embedding Generator (`rag/embeddings.py`)

**Purpose**: Convert text to vector embeddings for semantic search.

**Implementation**:
- Uses Sentence Transformers (all-MiniLM-L6-v2)
- Generates 384-dimensional vectors
- Supports batch processing
- Fallback to simple embeddings for demos

#### Vector Store (`rag/vector_store.py`)

**Purpose**: Store and retrieve document embeddings.

**Implementation**:
- ChromaDB for persistent storage
- Metadata filtering
- Similarity search
- Collection management

#### Context Retriever (`rag/retriever.py`)

**Purpose**: Retrieve relevant context for queries.

**Features**:
- Semantic search
- Hybrid retrieval (semantic + keyword)
- Similarity threshold filtering
- Context windowing
- Knowledge base updates

### 5. Utilities

#### API Simulator (`utils/api_simulator.py`)

**Purpose**: Simulate API responses for demonstration without real API keys.

**Simulates**:
- DataDog metrics, logs, monitors
- Postman collections, runs, environments
- Realistic data with random variations

#### Logger (`utils/logger.py`)

**Purpose**: Centralized logging with rich formatting.

**Features**:
- Console output with Rich
- File logging with JSON format
- Multiple log levels
- Structured logging

## Data Flow

### Simple Query Flow

```
User Query
    │
    ▼
Intelligence Agent
    │
    ├─> Classify Query Type
    │
    ├─> Route to MCP Server
    │   │
    │   ▼
    │   DataDog/Postman/RepoMapper
    │   │
    │   ▼
    │   Process & Return Data
    │
    ├─> Enhance with RAG Context
    │   │
    │   ▼
    │   Vector Store Query
    │   │
    │   ▼
    │   Retrieve Related Docs
    │
    ▼
Format & Return Response
```

### Multi-Domain Query Flow

```
User: "Show API metrics and run tests"
    │
    ▼
Intelligence Agent (Multi-Domain)
    │
    ├─────────────┬─────────────┐
    ▼             ▼             ▼
DataDog      Postman       RAG
    │             │             │
    ▼             ▼             ▼
Metrics      Test Run    Context
    │             │             │
    └─────────────┴─────────────┘
                  │
                  ▼
          Combine Results
                  │
                  ▼
         Return to User
```

## Technology Stack

### Core
- **Python 3.8+**: Main language
- **AsyncIO**: Asynchronous operations
- **Pydantic**: Configuration and validation

### AI/ML
- **Sentence Transformers**: Text embeddings
- **ChromaDB**: Vector database
- **LangChain**: LLM orchestration (optional)

### APIs
- **FastAPI**: Future web API
- **Requests/HTTPX**: HTTP clients

### Code Analysis
- **AST**: Python parsing
- **Tree-sitter**: Multi-language parsing
- **GitPython**: Git operations

### Development
- **Pytest**: Testing
- **Black**: Code formatting
- **MyPy**: Type checking

## Configuration

Configuration is managed through Pydantic settings with environment variable support:

```python
# config/datadog_config.py
class DataDogConfig(BaseSettings):
    api_key: str
    app_key: str
    site: str = "datadoghq.com"
    
    class Config:
        env_prefix = "DATADOG_"
```

## Security Considerations

1. **API Key Management**
   - Store in environment variables
   - Never commit to version control
   - Use .env files locally

2. **Input Validation**
   - Validate all user inputs
   - Sanitize file paths
   - Limit query complexity

3. **Access Control**
   - Sandbox repository analysis
   - Restrict file system access
   - Rate limiting for APIs

## Scalability

### Current Design
- Single-process synchronous execution
- In-memory caching
- Local vector store

### Future Enhancements
- Multi-process/distributed execution
- Redis caching layer
- Cloud vector database (Pinecone, Weaviate)
- API gateway for multiple clients
- WebSocket for real-time updates

## Performance Optimization

1. **Caching**
   - Repository analysis results
   - Embeddings cache
   - API response caching

2. **Batch Processing**
   - Batch embedding generation
   - Parallel API calls
   - Async operations

3. **Lazy Loading**
   - Load models on demand
   - Incremental repository scanning
   - Progressive result streaming

## Extension Points

### Adding a New MCP Server

```python
from mcp_servers.base_server import BaseServer

class NewServer(BaseServer):
    def __init__(self):
        super().__init__(name="NewServer", version="1.0.0")
    
    def get_capabilities(self) -> List[str]:
        return ["capability1", "capability2"]
    
    async def handle_query(self, query: str, context: Optional[Dict] = None):
        # Implementation
        pass
```

### Adding New Query Types

Update `QueryType` enum and add handler in `IntelligenceAgent`:

```python
class QueryType(Enum):
    NEW_TYPE = "new_type"

# In IntelligenceAgent
async def _handle_new_type_query(self, query: str, context: Optional[Dict]):
    # Implementation
    pass
```

## Testing Strategy

1. **Unit Tests**: Test individual components
2. **Integration Tests**: Test component interactions
3. **Simulation Mode**: Test without real APIs
4. **Example Scripts**: Demonstrate functionality

## Deployment

### Local Development
```bash
python main.py --interactive
```

### Production Considerations
- Use real API keys
- Enable proper logging
- Set up monitoring
- Configure rate limits
- Use production vector store

## Future Roadmap

1. **Web Interface**: React/Vue.js dashboard
2. **Real-time Updates**: WebSocket connections
3. **More Integrations**: Jira, GitHub, Jenkins, etc.
4. **Advanced Analytics**: Trend analysis, predictions
5. **Multi-tenant Support**: Workspace isolation
6. **API Gateway**: RESTful API for external clients
7. **Slack/Teams Bot**: Chat interface
8. **Custom Dashboards**: Configurable views
9. **Alert Automation**: Smart alerting based on patterns
10. **Cost Optimization**: Resource usage insights

## Contributing

See main README.md for contribution guidelines.
