# 🚀 Quick Start Guide

Get your New Relic Chatbot up and running in 5 minutes!

## ⚡ Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables
Create a `.env` file in the project root:

```env
NEW_RELIC_API_KEY=your_new_relic_api_key_here
NEW_RELIC_ACCOUNT_ID=your_new_relic_account_id_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Get Your API Keys

#### New Relic API Key
1. Go to [New Relic](https://newrelic.com/) and log in
2. Navigate to **Account Settings** → **API Keys**
3. Create a new API key with appropriate permissions
4. Copy the key to your `.env` file

#### New Relic Account ID
1. In New Relic, go to **Account Settings**
2. Your Account ID is at the top of the page
3. Copy it to your `.env` file

#### OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Create an account or sign in
3. Go to **API Keys** and create a new key
4. Copy it to your `.env` file

### 4. Test Your Setup
```bash
python test_setup.py
```

### 5. Start the Application
```bash
python run.py
```

Or directly with Streamlit:
```bash
streamlit run app.py
```

## 🎯 First Questions to Try

Once your chatbot is running, try these questions:

### Logging Issues
- "Why is there a spike in logging bytes?"
- "How do I troubleshoot high log ingestion?"

### Browser Performance
- "Why are browser event bytes high?"
- "How do I optimize frontend monitoring?"

### APM Monitoring
- "How do I troubleshoot slow response times?"
- "What causes APM performance issues?"

### General Questions
- "How do I set up New Relic alerts?"
- "What are the best practices for monitoring?"

## 🔧 Quick Actions

Use the sidebar buttons for instant analysis:
- **📊 Logging Bytes Spike**: Analyze logging data
- **📊 Browser Event Spike**: Check browser performance
- **📊 APM Performance Issues**: Troubleshoot applications
- **📊 Infrastructure Monitoring**: Check server metrics

## 🆘 Need Help?

### Common Issues

**"API connection failed"**
- Check your API keys in the `.env` file
- Verify your New Relic account has active applications

**"Unable to fetch metrics"**
- Ensure your API key has proper permissions
- Check if your New Relic account has data

**"Error generating response"**
- Verify your OpenAI API key is valid
- Check your internet connection

### Getting Support
- Run `python test_setup.py` to diagnose issues
- Check the full [README.md](README.md) for detailed instructions
- Review the troubleshooting section in the main documentation

## 🎉 You're Ready!

Your New Relic Chatbot is now ready to help you monitor and troubleshoot your applications. Ask any question about your New Relic metrics and get intelligent, actionable responses!

---

**Next Steps:**
- Explore the different types of questions you can ask
- Try the quick action buttons in the sidebar
- Check out the live metrics dashboard
- Learn about advanced features in the main README

Happy monitoring! 🚀 