"""API response simulator for demo purposes."""

import time
import random
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from utils.logger import get_logger

logger = get_logger(__name__)


class APISimulator:
    """Simulates API responses for DataDog and Postman."""
    
    def __init__(self, delay_ms: int = 100):
        """
        Initialize the API simulator.
        
        Args:
            delay_ms: Simulated API response delay in milliseconds
        """
        self.delay_ms = delay_ms
        logger.info(f"API Simulator initialized with {delay_ms}ms delay")
    
    def _simulate_delay(self):
        """Simulate network latency."""
        time.sleep(self.delay_ms / 1000.0)
    
    def simulate_datadog_metrics(
        self,
        query: str,
        time_range: int = 3600
    ) -> Dict[str, Any]:
        """
        Simulate DataDog metrics query response.
        
        Args:
            query: Metric query string
            time_range: Time range in seconds
            
        Returns:
            Simulated metrics data
        """
        self._simulate_delay()
        
        # Generate fake metric points
        now = int(datetime.now().timestamp())
        points = []
        
        for i in range(20):
            timestamp = now - (time_range // 20) * (20 - i)
            value = random.uniform(20, 80) + random.gauss(0, 5)
            points.append([timestamp * 1000, value])
        
        response = {
            "status": "ok",
            "series": [{
                "metric": query,
                "points": points,
                "scope": "host:web-server-01",
                "display_name": query,
                "unit": [{
                    "family": "percentage",
                    "scale_factor": 1,
                    "name": "percent",
                    "short_name": "%"
                }],
                "type": "line",
                "interval": time_range // 20,
                "aggregator": "avg"
            }],
            "from_date": now - time_range,
            "to_date": now,
            "query": query,
            "res_type": "time_series",
            "group_by": ["host"]
        }
        
        logger.info(f"Simulated DataDog metrics query: {query}")
        return response
    
    def simulate_datadog_logs(
        self,
        query: str,
        limit: int = 50
    ) -> Dict[str, Any]:
        """
        Simulate DataDog logs query response.
        
        Args:
            query: Log query string
            limit: Maximum number of logs to return
            
        Returns:
            Simulated logs data
        """
        self._simulate_delay()
        
        log_levels = ["INFO", "WARNING", "ERROR", "DEBUG"]
        services = ["api-gateway", "auth-service", "database", "cache"]
        
        logs = []
        for i in range(min(limit, 20)):
            log = {
                "id": f"log_{i}_{random.randint(1000, 9999)}",
                "timestamp": (datetime.now() - timedelta(minutes=i*5)).isoformat(),
                "status": random.choice(log_levels),
                "service": random.choice(services),
                "message": f"Sample log message {i} matching query: {query}",
                "attributes": {
                    "host": f"server-{random.randint(1, 5)}",
                    "env": "production",
                    "version": "1.2.3"
                }
            }
            logs.append(log)
        
        response = {
            "data": logs,
            "meta": {
                "page": {
                    "after": f"cursor_{random.randint(1000, 9999)}"
                },
                "elapsed": self.delay_ms,
                "request_id": f"req_{random.randint(100000, 999999)}"
            }
        }
        
        logger.info(f"Simulated DataDog logs query: {query} (returned {len(logs)} logs)")
        return response
    
    def simulate_datadog_monitors(self) -> Dict[str, Any]:
        """
        Simulate DataDog monitors list response.
        
        Returns:
            Simulated monitors data
        """
        self._simulate_delay()
        
        monitors = [
            {
                "id": 12345,
                "name": "High CPU Usage",
                "type": "metric alert",
                "query": "avg(last_5m):avg:system.cpu.user{*} > 80",
                "message": "CPU usage is above 80% on {{host.name}}",
                "tags": ["env:production", "team:platform"],
                "options": {
                    "notify_no_data": True,
                    "no_data_timeframe": 10
                },
                "overall_state": "OK",
                "created": "2024-01-15T10:00:00Z",
                "modified": "2024-01-20T15:30:00Z"
            },
            {
                "id": 12346,
                "name": "High Error Rate",
                "type": "metric alert",
                "query": "sum(last_10m):sum:http.errors{*}.as_count() > 100",
                "message": "Error rate is elevated: {{value}}",
                "tags": ["env:production", "team:api"],
                "options": {
                    "notify_no_data": False
                },
                "overall_state": "Alert",
                "created": "2024-01-10T08:00:00Z",
                "modified": "2024-01-22T09:15:00Z"
            },
            {
                "id": 12347,
                "name": "Low Disk Space",
                "type": "metric alert",
                "query": "min(last_15m):min:system.disk.free{*} < 10",
                "message": "Disk space below 10% on {{host.name}}",
                "tags": ["env:production", "team:infrastructure"],
                "options": {
                    "notify_no_data": True,
                    "no_data_timeframe": 20
                },
                "overall_state": "Warn",
                "created": "2024-01-05T12:00:00Z",
                "modified": "2024-01-18T14:45:00Z"
            }
        ]
        
        logger.info(f"Simulated DataDog monitors (returned {len(monitors)} monitors)")
        return monitors
    
    def simulate_postman_collections(self) -> Dict[str, Any]:
        """
        Simulate Postman collections list response.
        
        Returns:
            Simulated collections data
        """
        self._simulate_delay()
        
        collections = {
            "collections": [
                {
                    "id": "coll_123456",
                    "name": "Authentication API",
                    "owner": "12345",
                    "uid": "12345-coll_123456",
                    "createdAt": "2024-01-10T10:00:00.000Z",
                    "updatedAt": "2024-01-20T15:30:00.000Z"
                },
                {
                    "id": "coll_123457",
                    "name": "User Management API",
                    "owner": "12345",
                    "uid": "12345-coll_123457",
                    "createdAt": "2024-01-12T11:00:00.000Z",
                    "updatedAt": "2024-01-21T16:45:00.000Z"
                },
                {
                    "id": "coll_123458",
                    "name": "Payment Processing",
                    "owner": "12345",
                    "uid": "12345-coll_123458",
                    "createdAt": "2024-01-15T09:00:00.000Z",
                    "updatedAt": "2024-01-22T10:20:00.000Z"
                }
            ]
        }
        
        logger.info(f"Simulated Postman collections (returned {len(collections['collections'])} collections)")
        return collections
    
    def simulate_postman_collection_run(
        self,
        collection_id: str
    ) -> Dict[str, Any]:
        """
        Simulate running a Postman collection.
        
        Args:
            collection_id: Collection ID to run
            
        Returns:
            Simulated run results
        """
        self._simulate_delay()
        
        # Simulate longer delay for collection execution
        time.sleep(1.0)
        
        total_tests = random.randint(10, 30)
        passed_tests = int(total_tests * random.uniform(0.8, 1.0))
        failed_tests = total_tests - passed_tests
        
        run_result = {
            "run": {
                "id": f"run_{random.randint(100000, 999999)}",
                "collection_id": collection_id,
                "status": "finished",
                "started_at": (datetime.now() - timedelta(seconds=30)).isoformat(),
                "finished_at": datetime.now().isoformat(),
                "stats": {
                    "requests": {
                        "total": total_tests,
                        "failed": failed_tests,
                        "pending": 0
                    },
                    "assertions": {
                        "total": total_tests * 3,
                        "failed": failed_tests * 2,
                        "pending": 0
                    }
                },
                "executions": [
                    {
                        "item": {
                            "name": f"Request {i+1}"
                        },
                        "response": {
                            "code": 200 if i < passed_tests else random.choice([400, 500]),
                            "status": "OK" if i < passed_tests else "Error",
                            "responseTime": random.randint(100, 500)
                        }
                    }
                    for i in range(min(total_tests, 10))
                ]
            }
        }
        
        logger.info(f"Simulated Postman collection run: {collection_id} ({passed_tests}/{total_tests} passed)")
        return run_result
    
    def simulate_postman_environments(self) -> Dict[str, Any]:
        """
        Simulate Postman environments list response.
        
        Returns:
            Simulated environments data
        """
        self._simulate_delay()
        
        environments = {
            "environments": [
                {
                    "id": "env_123456",
                    "name": "Development",
                    "owner": "12345",
                    "uid": "12345-env_123456",
                    "createdAt": "2024-01-05T10:00:00.000Z",
                    "updatedAt": "2024-01-20T15:30:00.000Z"
                },
                {
                    "id": "env_123457",
                    "name": "Staging",
                    "owner": "12345",
                    "uid": "12345-env_123457",
                    "createdAt": "2024-01-06T11:00:00.000Z",
                    "updatedAt": "2024-01-21T16:45:00.000Z"
                },
                {
                    "id": "env_123458",
                    "name": "Production",
                    "owner": "12345",
                    "uid": "12345-env_123458",
                    "createdAt": "2024-01-07T09:00:00.000Z",
                    "updatedAt": "2024-01-22T10:20:00.000Z"
                }
            ]
        }
        
        logger.info(f"Simulated Postman environments (returned {len(environments['environments'])} environments)")
        return environments


# Singleton instance
api_simulator = APISimulator()
