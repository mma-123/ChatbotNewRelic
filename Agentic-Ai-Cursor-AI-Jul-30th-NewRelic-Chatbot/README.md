# 🤖 New Relic Chatbot Assistant

An AI-powered chatbot that helps you monitor, troubleshoot, and understand your New Relic application metrics. Built with Python and Streamlit, this application provides intelligent responses to questions about logging bytes, browser events, APM performance, and more.

## 🚀 Features

### 💬 Intelligent Chatbot
- **Natural Language Processing**: Ask questions in plain English
- **Context-Aware Responses**: Understands New Relic terminology and concepts
- **Step-by-Step Guidance**: Provides actionable troubleshooting steps
- **Real-time Analysis**: Analyzes live metrics and data

### 📊 Live Metrics Dashboard
- **Logging Bytes Monitoring**: Track data ingestion spikes
- **Browser Event Analysis**: Monitor frontend performance
- **APM Performance Metrics**: Application response times and throughput
- **Infrastructure Monitoring**: CPU, memory, and system metrics

### 🔧 Quick Actions
- **One-Click Analysis**: Pre-built queries for common issues
- **Metric Spike Detection**: Automatic analysis of unusual patterns
- **Troubleshooting Guides**: Step-by-step resolution procedures
- **Best Practices**: New Relic monitoring recommendations

### 🎯 Supported Use Cases
- **Logging Bytes Spike**: "Why is there a spike in logging bytes?"
- **Browser Event Issues**: "What's causing high browser event bytes?"
- **APM Performance**: "How do I troubleshoot slow response times?"
- **Infrastructure Monitoring**: "What should I check for server issues?"
- **General Questions**: "Tell me about New Relic alerting"

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- New Relic account with API access
- OpenAI API key (for AI responses)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd NewRelic
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables
Create a `.env` file in the project root with your API credentials:

```env
# New Relic API Configuration
NEW_RELIC_API_KEY=your_new_relic_api_key_here
NEW_RELIC_ACCOUNT_ID=your_new_relic_account_id_here
NEW_RELIC_REGION=US

# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 4: Get Your API Keys

#### New Relic API Key
1. Log into your New Relic account
2. Go to **Account Settings** → **API Keys**
3. Create a new API key with appropriate permissions
4. Copy the API key to your `.env` file

#### New Relic Account ID
1. In New Relic, go to **Account Settings**
2. Your Account ID is displayed at the top of the page
3. Copy it to your `.env` file

#### OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Create an account or sign in
3. Go to **API Keys** section
4. Create a new API key
5. Copy it to your `.env` file

### Step 5: Run the Application
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### Getting Started
1. **Launch the Application**: Run `streamlit run app.py`
2. **Check API Status**: Click "🔑 Check API Status" in the sidebar
3. **Ask Your First Question**: Type a question in the chat interface

### Example Questions You Can Ask

#### Logging Metrics
- "Why is there a spike in logging bytes?"
- "How do I troubleshoot high log ingestion?"
- "What causes increased logging data?"

#### Browser Performance
- "Why are browser event bytes high?"
- "How do I optimize frontend monitoring?"
- "What affects browser performance metrics?"

#### APM Monitoring
- "How do I troubleshoot slow response times?"
- "What causes APM performance issues?"
- "How do I optimize application performance?"

#### General Monitoring
- "How do I set up New Relic alerts?"
- "What are the best practices for monitoring?"
- "How do I create custom dashboards?"

### Using Quick Actions
The sidebar provides quick access to common analyses:
- **📊 Logging Bytes Spike**: Analyze logging data ingestion
- **📊 Browser Event Spike**: Check browser performance
- **📊 APM Performance Issues**: Troubleshoot application performance
- **📊 Infrastructure Monitoring**: Check server metrics

### Understanding the Dashboard
- **Live Metrics**: Real-time data from your New Relic account
- **Chat History**: Complete conversation history
- **Metric Charts**: Visual representation of data trends
- **Suggestions**: AI-powered recommendations

## 🏗️ Architecture

### Core Components

#### 1. **NewRelicClient** (`newrelic_client.py`)
- Handles all New Relic API interactions
- Fetches metrics, applications, and alerts
- Provides data analysis capabilities

#### 2. **Chatbot Engine** (`chatbot_engine.py`)
- Processes natural language questions
- Uses OpenAI for intelligent responses
- Provides context-aware troubleshooting

#### 3. **Streamlit Interface** (`app.py`)
- Modern, responsive web interface
- Real-time chat functionality
- Interactive dashboards and charts

#### 4. **Configuration** (`config.py`)
- Centralized configuration management
- Environment variable handling
- API endpoint configuration

### Data Flow
1. **User Input** → Natural language question
2. **Intent Analysis** → Determine question type and context
3. **API Call** → Fetch relevant New Relic data
4. **AI Processing** → Generate intelligent response
5. **Response Display** → Show answer with charts and suggestions

## 🔧 Configuration Options

### Time Ranges
- 5 minutes
- 15 minutes
- 1 hour (default)
- 6 hours
- 24 hours
- 7 days

### Supported Metrics
- **APM**: Application performance monitoring
- **Browser**: Frontend user interactions
- **Infrastructure**: Server and system metrics
- **Logs**: Log data ingestion
- **Synthetics**: Synthetic monitoring
- **Workloads**: Workload monitoring

## 🚨 Troubleshooting

### Common Issues

#### API Connection Errors
- **Problem**: "API connection failed"
- **Solution**: Check your API keys in the `.env` file
- **Verification**: Use "🔑 Check API Status" button

#### No Data Displayed
- **Problem**: Metrics show "Unable to fetch"
- **Solution**: Verify your New Relic account has active applications
- **Check**: Ensure your API key has proper permissions

#### AI Response Errors
- **Problem**: "Error generating response"
- **Solution**: Verify your OpenAI API key is valid
- **Alternative**: Check internet connection

#### Application Won't Start
- **Problem**: Streamlit fails to start
- **Solution**: Ensure all dependencies are installed
- **Command**: `pip install -r requirements.txt`

### Debug Mode
To enable debug logging, add this to your `.env` file:
```env
DEBUG=true
```

## 🔒 Security Considerations

### API Key Security
- Never commit API keys to version control
- Use environment variables for sensitive data
- Rotate API keys regularly
- Use least-privilege access for API keys

### Data Privacy
- All data processing happens locally
- No sensitive data is stored permanently
- Chat history is session-based only

## 📈 Advanced Features

### Custom Metrics
You can extend the application to support custom metrics by:
1. Adding new methods to `NewRelicClient`
2. Updating the chatbot knowledge base
3. Creating new chart types in the UI

### Integration Possibilities
- **Slack Integration**: Send alerts to Slack channels
- **Email Notifications**: Configure email alerts
- **Custom Dashboards**: Create specialized monitoring views
- **Webhook Support**: Integrate with other monitoring tools

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Code Style
- Follow PEP 8 guidelines
- Add docstrings to all functions
- Include type hints
- Write comprehensive tests

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

### Getting Help
- **Documentation**: Check this README for common issues
- **New Relic Docs**: [New Relic Documentation](https://docs.newrelic.com/)
- **Streamlit Docs**: [Streamlit Documentation](https://docs.streamlit.io/)

### Reporting Issues
If you encounter problems:
1. Check the troubleshooting section above
2. Verify your API configuration
3. Check the application logs
4. Create an issue with detailed information

## 🎯 Roadmap

### Planned Features
- **Multi-language Support**: Support for multiple languages
- **Advanced Analytics**: Machine learning for anomaly detection
- **Mobile App**: Native mobile application
- **Team Collaboration**: Multi-user support
- **Custom Integrations**: Support for other monitoring tools

### Performance Improvements
- **Caching**: Implement response caching
- **Async Processing**: Non-blocking API calls
- **Optimized Queries**: More efficient data fetching
- **Real-time Updates**: WebSocket support for live data

---

**Happy Monitoring! 🚀**

This chatbot will help you become a New Relic monitoring expert by providing intelligent, context-aware assistance for all your monitoring and troubleshooting needs. 