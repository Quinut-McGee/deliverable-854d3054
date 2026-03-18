# NEAR Bot - "Which Blockchain" Question Monitor

A production-ready monitoring and content drafting bot that automatically detects high-intent blockchain-related questions on Reddit, Twitter, and Stack Overflow. Generates non-spammy, context-aware NEAR blockchain recommendations with a live dashboard for human review.

## Features

- **Multi-platform Monitoring**: Real-time monitoring of Reddit, Twitter, and Stack Overflow
- **AI-Powered Drafts**: Context-aware NEAR recommendations using LangChain and OpenAI
- **Live Dashboard**: FastAPI backend with real-time question tracking
- **GitHub Integration**: One-click approval syncs drafts to GitHub repository
- **Async Architecture**: Efficient async polling with jittered delays

## Architecture

```
project-root/
├── .env                    # Environment variables
├── config.py               # Global constants and API configs
├── db/monitor.db           # SQLite database
├── monitors/               # Platform-specific monitors
├── draft_engine/           # AI draft generation
├── dashboard/              # FastAPI backend + React frontend
├── sync/                   # GitHub integration
├── templates/              # Jinja2 templates
└── app.py                  # Main entrypoint
```

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and paths
   ```

3. **Initialize Database**:
   ```bash
   python init_db.py
   ```

4. **Run the Bot**:
   ```bash
   python app.py
   ```

## Configuration

Required environment variables in `.env`:

```env
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
TWITTER_BEARER_TOKEN=your_twitter_bearer_token
OPENAI_API_KEY=your_openai_api_key
GITHUB_REPO_PATH=/path/to/your/near-content/drafts
```

## Usage

1. **Start the bot**: The monitors will automatically begin scanning for blockchain questions
2. **Access dashboard**: Open http://localhost:8000 to view detected questions
3. **Generate drafts**: Click "Generate Draft" to create AI-powered responses
4. **Approve & sync**: Approve drafts to automatically sync to GitHub

## API Endpoints

- `GET /api/questions` - List all detected questions
- `POST /api/generate_draft/{id}` - Generate draft for specific question
- `POST /api/approve/{id}` - Approve and sync draft to GitHub

## Monitoring Platforms

- **Reddit**: Monitors r/cryptocurrency, r/blockchain, r/ethereum, r/web3
- **Twitter**: Searches for blockchain keywords in recent tweets
- **Stack Overflow**: Monitors blockchain-tagged questions with keywords

## Keywords Monitored

- "which blockchain"
- "best blockchain" 
- "recommend blockchain"

## License

MIT License - see LICENSE file for details.