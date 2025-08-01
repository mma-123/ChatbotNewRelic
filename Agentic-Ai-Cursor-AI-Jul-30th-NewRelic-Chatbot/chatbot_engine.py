import openai
from typing import Dict, List, Optional
from config import Config
from newrelic_client import NewRelicClient

class NewRelicChatbot:
    def __init__(self):
        # Initialize OpenAI client with error handling
        try:
            if Config.OPENAI_API_KEY and Config.OPENAI_API_KEY != "your_openai_api_key_here":
                self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
                self.openai_available = True
                print("✅ OpenAI client initialized successfully!")
            else:
                self.client = None
                self.openai_available = False
                print("❌ OpenAI API key not configured")
        except Exception as e:
            print(f"❌ Error initializing OpenAI client: {e}")
            self.client = None
            self.openai_available = False
            
        # Initialize New Relic client
        self.nr_client = NewRelicClient()
        
        # Knowledge base for New Relic concepts
        self.knowledge_base = {
            "logging_bytes": {
                "description": "Logging bytes represent the amount of log data ingested by New Relic",
                "common_issues": [
                    "Increased application logging",
                    "New deployments with verbose logging",
                    "Application errors generating excessive logs",
                    "Changes in log levels"
                ],
                "troubleshooting_steps": [
                    "Check application logs for errors",
                    "Review log levels in configuration",
                    "Investigate recent deployments",
                    "Monitor for application exceptions"
                ]
            },
            "browser_event_bytes": {
                "description": "Browser event bytes represent frontend user interactions and performance data",
                "common_issues": [
                    "Increased user traffic",
                    "New features with enhanced tracking",
                    "JavaScript errors",
                    "Changes in browser instrumentation"
                ],
                "troubleshooting_steps": [
                    "Check for increased user activity",
                    "Review browser error rates",
                    "Investigate new frontend features",
                    "Monitor JavaScript performance"
                ]
            },
            "apm_metrics": {
                "description": "APM (Application Performance Monitoring) metrics track application performance",
                "common_issues": [
                    "Slow response times",
                    "High error rates",
                    "Database performance issues",
                    "External service dependencies"
                ],
                "troubleshooting_steps": [
                    "Check application response times",
                    "Review error rates and types",
                    "Investigate database query performance",
                    "Monitor external service calls"
                ]
            }
        }
    
    def process_question(self, user_question: str) -> Dict:
        """Process user question and return comprehensive response"""
        try:
            # Analyze the question to determine intent
            intent = self._analyze_intent(user_question)
            
            if intent.get("type") == "metric_spike":
                return self._handle_metric_spike_question(user_question, intent)
            elif intent.get("type") == "troubleshooting":
                return self._handle_troubleshooting_question(user_question, intent)
            elif intent.get("type") == "general_info":
                return self._handle_general_question(user_question, intent)
            else:
                return self._handle_general_question(user_question, intent)
                
        except Exception as e:
            return {
                "response": f"I encountered an error while processing your question: {str(e)}",
                "type": "error",
                "suggestions": [
                    "Please check your New Relic API configuration",
                    "Ensure your API keys are properly set",
                    "Try rephrasing your question"
                ]
            }
    
    def _analyze_intent(self, question: str) -> Dict:
        """Analyze user question to determine intent and extract relevant information"""
        question_lower = question.lower()
        
        # Check for metric spike questions
        if any(word in question_lower for word in ["spike", "increase", "high", "elevated"]):
            if "logging" in question_lower or "bytes" in question_lower:
                return {"type": "metric_spike", "metric": "logging", "focus": "logging_bytes"}
            elif "browser" in question_lower or "event" in question_lower:
                return {"type": "metric_spike", "metric": "browser", "focus": "browser_event_bytes"}
            elif "apm" in question_lower or "performance" in question_lower:
                return {"type": "metric_spike", "metric": "apm", "focus": "apm_metrics"}
        
        # Check for troubleshooting questions
        if any(word in question_lower for word in ["how to", "what should", "steps", "guide", "troubleshoot"]):
            return {"type": "troubleshooting", "topic": "general"}
        
        # Check for general information questions
        if any(word in question_lower for word in ["what is", "explain", "tell me about", "information"]):
            return {"type": "general_info", "topic": "general"}
        
        return {"type": "general", "topic": "general"}
    
    def _handle_metric_spike_question(self, question: str, intent: Dict) -> Dict:
        """Handle questions about metric spikes"""
        metric_type = intent.get("metric", "general")
        time_range = self._extract_time_range(question)
        
        # Get actual data from New Relic
        spike_analysis = self.nr_client.get_metric_spike_analysis(metric_type, time_range)
        
        # Generate AI response
        prompt = f"""
        A user is asking about a spike in {metric_type} metrics in New Relic. 
        Here's the analysis data: {spike_analysis}
        
        Please provide a comprehensive response that:
        1. Explains what {metric_type} metrics represent
        2. Analyzes the potential causes of the spike
        3. Provides step-by-step troubleshooting guidance
        4. Suggests preventive measures
        
        User question: {question}
        """
        
        ai_response = self._get_ai_response(prompt)
        
        return {
            "response": ai_response,
            "type": "metric_spike",
            "metric_type": metric_type,
            "time_range": time_range,
            "data": spike_analysis,
            "suggestions": [
                "Check recent deployments",
                "Monitor error rates",
                "Review application logs",
                "Investigate user traffic patterns"
            ]
        }
    
    def _handle_troubleshooting_question(self, question: str, intent: Dict) -> Dict:
        """Handle troubleshooting questions"""
        prompt = f"""
        A user is asking for troubleshooting guidance for New Relic monitoring.
        Please provide step-by-step guidance for: {question}
        
        Include:
        1. Initial investigation steps
        2. Common causes and solutions
        3. Advanced troubleshooting techniques
        4. When to escalate issues
        """
        
        ai_response = self._get_ai_response(prompt)
        
        return {
            "response": ai_response,
            "type": "troubleshooting",
            "suggestions": [
                "Check New Relic documentation",
                "Review alert policies",
                "Monitor dashboards",
                "Contact support if needed"
            ]
        }
    
    def _handle_general_question(self, question: str, intent: Dict) -> Dict:
        """Handle general information questions"""
        prompt = f"""
        A user is asking a general question about New Relic monitoring: {question}
        
        Please provide a helpful response that:
        1. Answers their specific question
        2. Provides relevant context
        3. Suggests related topics they might be interested in
        4. Includes practical tips if applicable
        """
        
        ai_response = self._get_ai_response(prompt)
        
        return {
            "response": ai_response,
            "type": "general_info",
            "suggestions": [
                "Explore New Relic dashboards",
                "Review monitoring best practices",
                "Check alert configurations",
                "Learn about APM features"
            ]
        }
    
    def _extract_time_range(self, question: str) -> str:
        """Extract time range from user question"""
        question_lower = question.lower()
        
        if "5 minutes" in question_lower or "5 min" in question_lower:
            return "5 minutes"
        elif "15 minutes" in question_lower or "15 min" in question_lower:
            return "15 minutes"
        elif "6 hours" in question_lower or "6 hr" in question_lower:
            return "6 hours"
        elif "24 hours" in question_lower or "1 day" in question_lower:
            return "24 hours"
        elif "7 days" in question_lower or "1 week" in question_lower:
            return "7 days"
        else:
            return "1 hour"  # Default
    
    def _get_ai_response(self, prompt: str) -> str:
        """Get AI response using OpenAI"""
        if not self.openai_available or not self.client:
            return "I'm currently running in demo mode without AI capabilities. Please set up your OpenAI API key to enable full AI-powered responses. For now, I can provide basic New Relic guidance and help you explore metrics."
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a New Relic monitoring expert. Provide helpful, accurate, and actionable advice about New Relic monitoring, troubleshooting, and best practices."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"❌ OpenAI API Error: {e}")
            return f"I'm having trouble generating a response right now. Please try again later. Error: {str(e)}"
    
    def get_quick_actions(self) -> List[Dict]:
        """Get list of quick actions for common questions"""
        return [
            {
                "title": "Logging Bytes Spike",
                "description": "Investigate increased logging data ingestion",
                "action": "analyze_logging_spike"
            },
            {
                "title": "Browser Event Spike",
                "description": "Check browser performance and user interactions",
                "action": "analyze_browser_spike"
            },
            {
                "title": "APM Performance Issues",
                "description": "Troubleshoot application performance problems",
                "action": "analyze_apm_issues"
            },
            {
                "title": "Infrastructure Monitoring",
                "description": "Check server and infrastructure metrics",
                "action": "analyze_infrastructure"
            }
        ]
    
    def get_help_topics(self) -> List[Dict]:
        """Get list of help topics"""
        return [
            {
                "topic": "Logging Bytes",
                "description": "Understanding and troubleshooting logging data ingestion",
                "keywords": ["logging", "bytes", "ingestion", "logs"]
            },
            {
                "topic": "Browser Events",
                "description": "Frontend performance and user interaction monitoring",
                "keywords": ["browser", "events", "frontend", "javascript"]
            },
            {
                "topic": "APM Monitoring",
                "description": "Application performance monitoring and optimization",
                "keywords": ["apm", "performance", "response time", "throughput"]
            },
            {
                "topic": "Alert Management",
                "description": "Setting up and managing New Relic alerts",
                "keywords": ["alerts", "policies", "notifications", "thresholds"]
            }
        ] 