import json

def query_operational_anomalies(anomaly_type: str) -> list:
    return [
        {"order_id": "ORD-9021", "supplier": "Acro Logistics", "issue": "Price Spike +28%", "impact": "$12,400"},
        {"order_id": "ORD-4412", "supplier": "Pacific Supply", "issue": "Shipping Delay +7 Days", "impact": "$5,200"}
    ]

class OperationalExceptionAgent:
    def __init__(self, name: str = "Daxwell Ops AI Agent"):
        self.name = name

    def evaluate_and_recommend(self, alert_type: str) -> str:
        anomalies = query_operational_anomalies(alert_type)
        
        report = f"""
==================================================
🤖 AGENTIC AI OPERATIONAL EXCEPTION REPORT
==================================================
Trigger Event: {alert_type}
Anomalies Retrieved: {len(anomalies)} critical exceptions found.

Diagnostic Summary:
- {anomalies[0]['order_id']} ({anomalies[0]['supplier']}): {anomalies[0]['issue']} | Impact: {anomalies[0]['impact']}
- {anomalies[1]['order_id']} ({anomalies[1]['supplier']}): {anomalies[1]['issue']} | Impact: {anomalies[1]['impact']}

Automated Recommendations:
1. Trigger supplier penalty evaluation for Acro Logistics.
2. Re-route safety stock allocations to secondary fulfillment centers.
3. Update inventory buffer limits by +15%.
==================================================
"""
        return report

if __name__ == "__main__":
    agent = OperationalExceptionAgent()
    print(agent.evaluate_and_recommend("Pricing & Shipping Anomalies"))
