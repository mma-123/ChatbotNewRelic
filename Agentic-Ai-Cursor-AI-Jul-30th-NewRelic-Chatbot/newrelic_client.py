import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from config import Config

class NewRelicClient:
    def __init__(self):
        self.api_key = Config.NEW_RELIC_API_KEY
        self.account_id = Config.NEW_RELIC_ACCOUNT_ID
        self.base_url = Config.NR_API_BASE_URL
        self.graphql_url = Config.NR_GRAPHQL_URL
        self.headers = {
            'X-API-Key': self.api_key,
            'Content-Type': 'application/json'
        }
    
    def _make_request(self, url: str, method: str = 'GET', data: Dict = None) -> Dict:
        """Make HTTP request to New Relic API"""
        try:
            if method == 'GET':
                response = requests.get(url, headers=self.headers)
            elif method == 'POST':
                response = requests.post(url, headers=self.headers, json=data)
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {'error': f'API request failed: {str(e)}'}
    
    def get_apm_applications(self) -> List[Dict]:
        """Get list of APM applications"""
        url = f"{self.base_url}/applications.json"
        response = self._make_request(url)
        return response.get('applications', [])
    
    def get_apm_metrics(self, app_id: str, metric_names: List[str], 
                        time_range: str = "1 hour") -> Dict:
        """Get APM metrics for a specific application"""
        end_time = datetime.utcnow()
        start_time = self._parse_time_range(time_range, end_time)
        
        url = f"{self.base_url}/applications/{app_id}/metrics.json"
        params = {
            'names[]': metric_names,
            'from': start_time.isoformat(),
            'to': end_time.isoformat(),
            'summarize': True
        }
        
        response = self._make_request(url, data=params)
        return response
    
    def get_logging_metrics(self, time_range: str = "1 hour") -> Dict:
        """Get logging metrics including bytes ingested"""
        end_time = datetime.utcnow()
        start_time = self._parse_time_range(time_range, end_time)
        
        # GraphQL query for logging metrics
        query = """
        {
          actor {
            account(id: %s) {
              nrql(query: "SELECT sum(logging.bytesIngested) FROM Log WHERE timestamp > '%s' TIMESERIES") {
                results
              }
            }
          }
        }
        """ % (self.account_id, start_time.isoformat())
        
        response = self._make_request(self.graphql_url, method='POST', data={'query': query})
        return response
    
    def get_browser_metrics(self, time_range: str = "1 hour") -> Dict:
        """Get browser metrics including event bytes"""
        end_time = datetime.utcnow()
        start_time = self._parse_time_range(time_range, end_time)
        
        query = """
        {
          actor {
            account(id: %s) {
              nrql(query: "SELECT sum(browser.eventsIngested) FROM BrowserInteraction WHERE timestamp > '%s' TIMESERIES") {
                results
              }
            }
          }
        }
        """ % (self.account_id, start_time.isoformat())
        
        response = self._make_request(self.graphql_url, method='POST', data={'query': query})
        return response
    
    def get_infrastructure_metrics(self, time_range: str = "1 hour") -> Dict:
        """Get infrastructure metrics"""
        end_time = datetime.utcnow()
        start_time = self._parse_time_range(time_range, end_time)
        
        query = """
        {
          actor {
            account(id: %s) {
              nrql(query: "SELECT average(cpuPercent), average(memoryPercent) FROM SystemSample WHERE timestamp > '%s' TIMESERIES") {
                results
              }
            }
          }
        }
        """ % (self.account_id, start_time.isoformat())
        
        response = self._make_request(self.graphql_url, method='POST', data={'query': query})
        return response
    
    def get_workloads(self) -> List[Dict]:
        """Get list of workloads"""
        query = """
        {
          actor {
            account(id: %s) {
              workloads {
                entities {
                  guid
                  name
                  status
                }
              }
            }
          }
        }
        """ % self.account_id
        
        response = self._make_request(self.graphql_url, method='POST', data={'query': query})
        return response.get('data', {}).get('actor', {}).get('account', {}).get('workloads', {}).get('entities', [])
    
    def get_alert_policies(self) -> List[Dict]:
        """Get alert policies"""
        url = f"{self.base_url}/alert_policies.json"
        response = self._make_request(url)
        return response.get('policies', [])
    
    def get_alert_violations(self, time_range: str = "1 hour") -> List[Dict]:
        """Get recent alert violations"""
        end_time = datetime.utcnow()
        start_time = self._parse_time_range(time_range, end_time)
        
        url = f"{self.base_url}/alerts_violations.json"
        params = {
            'filter[from]': start_time.isoformat(),
            'filter[to]': end_time.isoformat()
        }
        
        response = self._make_request(url, data=params)
        return response.get('violations', [])
    
    def _parse_time_range(self, time_range: str, end_time: datetime) -> datetime:
        """Parse time range string and return start time"""
        time_range_lower = time_range.lower()
        
        if '5 minutes' in time_range_lower:
            return end_time - timedelta(minutes=5)
        elif '15 minutes' in time_range_lower:
            return end_time - timedelta(minutes=15)
        elif '1 hour' in time_range_lower:
            return end_time - timedelta(hours=1)
        elif '6 hours' in time_range_lower:
            return end_time - timedelta(hours=6)
        elif '24 hours' in time_range_lower or '1 day' in time_range_lower:
            return end_time - timedelta(days=1)
        elif '7 days' in time_range_lower or '1 week' in time_range_lower:
            return end_time - timedelta(days=7)
        else:
            return end_time - timedelta(hours=1)  # Default to 1 hour
    
    def get_metric_spike_analysis(self, metric_type: str, time_range: str = "1 hour") -> Dict:
        """Analyze metric spikes for specific metric types"""
        if metric_type == "logging":
            return self._analyze_logging_spike(time_range)
        elif metric_type == "browser":
            return self._analyze_browser_spike(time_range)
        elif metric_type == "apm":
            return self._analyze_apm_spike(time_range)
        else:
            return {"error": f"Unsupported metric type: {metric_type}"}
    
    def _analyze_logging_spike(self, time_range: str) -> Dict:
        """Analyze logging bytes spike"""
        logging_data = self.get_logging_metrics(time_range)
        
        # This would include more sophisticated analysis
        return {
            "metric_type": "logging",
            "analysis": "Logging bytes spike analysis",
            "data": logging_data,
            "recommendations": [
                "Check for increased application logging",
                "Review log levels and verbosity",
                "Investigate new deployments or code changes",
                "Monitor application errors and exceptions"
            ]
        }
    
    def _analyze_browser_spike(self, time_range: str) -> Dict:
        """Analyze browser event bytes spike"""
        browser_data = self.get_browser_metrics(time_range)
        
        return {
            "metric_type": "browser",
            "analysis": "Browser event bytes spike analysis",
            "data": browser_data,
            "recommendations": [
                "Check for increased user traffic",
                "Review browser instrumentation",
                "Investigate new features or deployments",
                "Monitor for JavaScript errors"
            ]
        }
    
    def _analyze_apm_spike(self, time_range: str) -> Dict:
        """Analyze APM metrics spike"""
        apm_apps = self.get_apm_applications()
        
        return {
            "metric_type": "apm",
            "analysis": "APM metrics spike analysis",
            "data": {"applications": apm_apps},
            "recommendations": [
                "Check application performance",
                "Review response times and throughput",
                "Investigate database queries",
                "Monitor external service calls"
            ]
        } 