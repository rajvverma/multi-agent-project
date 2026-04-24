# Multi-Agent Research Pipeline

A sophisticated AI-powered research system that uses multiple specialized agents to conduct comprehensive research on any topic. The pipeline combines web search, content scraping, report writing, and quality assessment to generate detailed research reports.

## 🚀 Features

- **Multi-Agent Architecture**: Leverages specialized AI agents for different tasks
- **Web Search Integration**: Uses Tavily API for real-time web searches
- **Content Scraping**: Extracts detailed content from relevant URLs
- **Automated Report Generation**: Creates structured, professional research reports
- **Quality Assessment**: Built-in critic agent evaluates report quality
- **Real-time Progress Tracking**: Visual feedback throughout the research process

## 🏗️ Architecture

The system consists of four main components:

### 1. Search Agent
- Conducts web searches using Tavily API
- Finds recent, reliable information on any topic
- Returns titles, URLs, and content snippets

### 2. Web Scraper Agent
- Selects most relevant URLs from search results
- Scrapes and cleans content from web pages
- Provides deeper understanding of the topic

### 3. Writer Chain
- Synthesizes search results and scraped content
- Generates structured research reports
- Follows professional report formatting

### 4. Critic Chain
- Evaluates generated reports
- Provides quality scores and feedback
- Identifies strengths and areas for improvement

## 📋 Requirements

- Python 3.8+
- OpenAI API key
- Tavily API key
- Required Python packages (see requirements.txt)

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd multi_agent_project
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create .env file with your API keys
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

## 🚀 Usage

Run the research pipeline:

```bash
python pipeline.py
```

When prompted, enter your research topic (e.g., "latest developments in renewable energy", "AI ethics concerns", etc.).

### Example Output

The pipeline will:
1. **Step 1**: Search for relevant information
2. **Step 2**: Scrape detailed content from top sources
3. **Step 3**: Generate a comprehensive research report
4. **Step 4**: Evaluate the report quality

## 📁 Project Structure

```
multi_agent_project/
├── agents.py          # Agent definitions and chains
├── tools.py           # Web search and scraping tools
├── pipeline.py        # Main research pipeline
├── requirements.txt   # Python dependencies
├── .env              # Environment variables (API keys)
└── README.md         # This file
```

## 🔧 Configuration

### API Keys Required
- **OpenAI API Key**: For GPT-4o-mini model access
- **Tavily API Key**: For web search functionality

### Model Configuration
- Model: `gpt-4o-mini`
- Temperature: `0` (for consistent, factual responses)

## 📊 Report Structure

Generated reports include:
- **Introduction**: Overview of the topic
- **Key Findings**: Minimum 3 well-explained points
- **Conclusion**: Summary and insights
- **Sources**: All referenced URLs

## 🎯 Quality Assessment

The critic agent evaluates reports based on:
- **Score**: X/10 rating
- **Strengths**: What the report does well
- **Areas to Improve**: Suggestions for enhancement
- **One-line verdict**: Quick assessment summary

## 🔍 Example Research Topics

- "Latest developments in quantum computing"
- "Climate change impact on agriculture"
- "Future of space exploration"
- "AI in healthcare applications"
- "Renewable energy innovations 2024"

## 🐛 Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure your `.env` file contains valid API keys
2. **Network Issues**: Check your internet connection for web scraping
3. **Rate Limits**: API providers may have usage limits
4. **Empty Results**: Try refining your search query

### Error Messages

- `TypeError: BaseModel.__init__() takes 1 positional argument but 2 were given`
  - Fixed by ensuring `StrOutputParser()` is properly instantiated

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **LangChain**: For the agent framework
- **OpenAI**: For GPT-4o-mini model
- **Tavily**: For web search API
- **BeautifulSoup**: For web scraping

---

**Note**: This tool is designed for research and informational purposes. Always verify critical information from multiple sources.