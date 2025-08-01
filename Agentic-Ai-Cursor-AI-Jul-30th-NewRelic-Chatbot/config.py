import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # New Relic API Configuration
    NEW_RELIC_API_KEY = os.getenv('NEW_RELIC_API_KEY', 'NRAK-3JUBXSLK2VHNVHQPWNKRI0NB6WI')
    NEW_RELIC_ACCOUNT_ID = os.getenv('NEW_RELIC_ACCOUNT_ID', 'your_account_id_here')
    NEW_RELIC_REGION = os.getenv('NEW_RELIC_REGION', 'US')
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', 'your_openai_api_key_here')
    
    # Application Configuration
    APP_TITLE = "New Relic Chatbot Assistant"
    APP_DESCRIPTION = "Your AI-powered New Relic monitoring and troubleshooting assistant"
    
    # New Relic API Endpoints
    NR_API_BASE_URL = "https://api.newrelic.com/v2"
    NR_GRAPHQL_URL = "https://api.newrelic.com/graphql"
    
    # Default time ranges for metrics
    DEFAULT_TIME_RANGE = "1 hour"
    METRIC_TIME_RANGES = ["5 minutes", "15 minutes", "1 hour", "6 hours", "24 hours", "7 days"]
    
    # Supported metric types
    SUPPORTED_METRICS = [
        "apm",
        "browser",
        "mobile",
        "infrastructure",
        "logs",
        "synthetics",
        "workloads"
    ] 