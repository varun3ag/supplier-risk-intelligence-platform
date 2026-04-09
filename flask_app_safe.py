from flask import Flask, jsonify
from datetime import datetime
import openai
import os

# Get API key from environment variable (NOT hardcoded!)
openai.api_key = os.getenv('OPENAI_API_KEY')

# Verify API key is set
if not openai.api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set!")

app = Flask(__name__)

suppliers_data = [
    {'name': 'ABC Manufacturing', 'region': 'Asia', 'on_time': 92, 'defect': 1.2, 'cost': 2, 'late_days': 3},
    {'name': 'XYZ Corporation', 'region': 'Europe', 'on_time': 75, 'defect': 3.5, 'cost': -8, 'late_days': 10},
    {'name': 'Global Parts Inc', 'region': 'Americas', 'on_time': 88, 'defect': 2.1, 'cost': 5, 'late_days': 6},
    {'name': 'FastShip Logistics', 'region': 'Asia', 'on_time': 95, 'defect': 0.8, 'cost': 1, 'late_days': 2},
    {'name': 'Quality Suppliers', 'region': 'Europe', 'on_time': 82, 'defect': 2.8, 'cost': 8, 'late_days': 7},
    {'name': 'Metro Components', 'region': 'Americas', 'on_time': 78, 'defect': 4.2, 'cost': -5, 'late_days': 12},
    {'name': 'Premium Materials', 'region': 'Asia', 'on_time': 91, 'defect': 1.5, 'cost': 3, 'late_days': 4},
    {'name': 'Budget Options', 'region': 'Europe', 'on_time': 70, 'defect': 5.1, 'cost': -15, 'late_days': 14},
    {'name': 'Reliable Industries', 'region': 'Americas', 'on_time': 93, 'defect': 0.9, 'cost': 2, 'late_days': 2},
    {'name': 'Eco Suppliers', 'region': 'Asia', 'on_time': 85, 'defect': 2.2, 'cost': 6, 'late_days': 5},
    {'name': 'TechParts Ltd', 'region': 'Europe', 'on_time': 89, 'defect': 1.8, 'cost': 4, 'late_days': 5},
    {'name': 'Pacific Imports', 'region': 'Asia', 'on_time': 81, 'defect': 3.2, 'cost': 7, 'late_days': 8},
    {'name': 'Nordic Supply', 'region': 'Europe', 'on_time': 94, 'defect': 0.7, 'cost': 1, 'late_days': 2},
    {'name': 'Southern Logistics', 'region': 'Americas', 'on_time': 76, 'defect': 4.5, 'cost': -10, 'late_days': 13},
    {'name': 'Eastern Materials', 'region': 'Asia', 'on_time': 87, 'defect': 2.4, 'cost': 6, 'late_days': 6},
    {'name': 'Western Components', 'region': 'Americas', 'on_time': 86, 'defect': 2.6, 'cost': 9, 'late_days': 7},
    {'name': 'Central Traders', 'region': 'Europe', 'on_time': 79, 'defect': 3.8, 'cost': -6, 'late_days': 11},
    {'name': 'Northern Industrial', 'region': 'Americas', 'on_time': 90, 'defect': 1.1, 'cost': 2, 'late_days': 3},
    {'name': 'Coastal Partners', 'region': 'Asia', 'on_time': 88, 'defect': 2.3, 'cost': 5, 'late_days': 5},
    {'name': 'Diamond Suppliers', 'region': 'Europe', 'on_time': 92, 'defect': 1.4, 'cost': 3, 'late_days': 4},
    {'name': 'Summit Trading', 'region': 'Asia', 'on_time': 77, 'defect': 4.8, 'cost': -12, 'late_days': 15},
    {'name': 'Pioneer Parts', 'region': 'Americas', 'on_time': 84, 'defect': 2.9, 'cost': 7, 'late_days': 8},
    {'name': 'Elite Manufacturing', 'region': 'Europe', 'on_time': 93, 'defect': 0.6, 'cost': 1, 'late_days': 2},
    {'name': 'Horizon Logistics', 'region': 'Asia', 'on_time': 80, 'defect': 3.6, 'cost': 8, 'late_days': 9},
    {'name': 'Victory Supplies', 'region': 'Americas', 'on_time': 85, 'defect': 2.5, 'cost': 6, 'late_days': 6},
    {'name': 'Crystal Materials', 'region': 'Europe', 'on_time': 91, 'defect': 1.6, 'cost': 3, 'late_days': 3},
    {'name': 'Nexus Components', 'region': 'Asia', 'on_time': 89, 'defect': 1.9, 'cost': 4, 'late_days': 5},
    {'name': 'Aurora Trading', 'region': 'Americas', 'on_time': 82, 'defect': 3.1, 'cost': 8, 'late_days': 8},
    {'name': 'Zenith Industrial', 'region': 'Europe', 'on_time': 94, 'defect': 0.8, 'cost': 1, 'late_days': 2},
    {'name': 'Phoenix Suppliers', 'region': 'Asia', 'on_time': 78, 'defect': 4.1, 'cost': -7, 'late_days': 12},
    {'name': 'Quantum Parts', 'region': 'Americas', 'on_time': 87, 'defect': 2.2, 'cost': 5, 'late_days': 5},
    {'name': 'Stellar Manufacturing', 'region': 'Europe', 'on_time': 90, 'defect': 1.3, 'cost': 2, 'late_days': 3},
    {'name': 'Apex Logistics', 'region': 'Asia', 'on_time': 76, 'defect': 4.9, 'cost': -14, 'late_days': 16},
    {'name': 'Crown Traders', 'region': 'Americas', 'on_time': 88, 'defect': 2.4, 'cost': 6, 'late_days': 6},
    {'name': 'Fusion Components', 'region': 'Europe', 'on_time': 92, 'defect': 1.1, 'cost': 2, 'late_days': 2},
    {'name': 'Galaxy Materials', 'region': 'Asia', 'on_time': 84, 'defect': 3.0, 'cost': 7, 'late_days': 7},
    {'name': 'Harmony Supplies', 'region': 'Americas', 'on_time': 81, 'defect': 3.7, 'cost': -9, 'late_days': 10},
    {'name': 'Infinite Parts', 'region': 'Europe', 'on_time': 93, 'defect': 0.9, 'cost': 1, 'late_days': 3},
    {'name': 'Jewel Manufacturing', 'region': 'Asia', 'on_time': 86, 'defect': 2.6, 'cost': 6, 'late_days': 6},
    {'name': 'Kinetic Trading', 'region': 'Americas', 'on_time': 79, 'defect': 4.3, 'cost': -8, 'late_days': 12},
    {'name': 'Luna Logistics', 'region': 'Europe', 'on_time': 91, 'defect': 1.7, 'cost': 4, 'late_days': 4},
    {'name': 'Momentum Industries', 'region': 'Asia', 'on_time': 89, 'defect': 2.0, 'cost': 5, 'late_days': 5},
    {'name': 'Nova Suppliers', 'region': 'Americas', 'on_time': 83, 'defect': 2.8, 'cost': 7, 'late_days': 8},
    {'name': 'Orbit Components', 'region': 'Europe', 'on_time': 94, 'defect': 0.7, 'cost': 1, 'late_days': 2},
    {'name': 'Prism Materials', 'region': 'Asia', 'on_time': 77, 'defect': 4.6, 'cost': -11, 'late_days': 14},
    {'name': 'Quantum Trading', 'region': 'Americas', 'on_time': 87, 'defect': 2.3, 'cost': 5, 'late_days': 5},
    {'name': 'Rhythm Manufacturing', 'region': 'Europe', 'on_time': 92, 'defect': 1.2, 'cost': 3, 'late_days': 3},
    {'name': 'Sonic Logistics', 'region': 'Asia', 'on_time': 80, 'defect': 3.9, 'cost': -10, 'late_days': 11},
    {'name': 'Titan Supplies', 'region': 'Americas', 'on_time': 85, 'defect': 2.7, 'cost': 6, 'late_days': 7},
    {'name': 'Unity Parts', 'region': 'Europe', 'on_time': 90, 'defect': 1.4, 'cost': 2, 'late_days': 3},
    {'name': 'Victory Manufacturing', 'region': 'Asia', 'on_time': 88, 'defect': 2.1, 'cost': 4, 'late_days': 5},
    {'name': 'Wavelength Trading', 'region': 'Americas', 'on_time': 84, 'defect': 2.9, 'cost': 7, 'late_days': 8},
    {'name': 'X-Factor Logistics', 'region': 'Europe', 'on_time': 91, 'defect': 1.6, 'cost': 3, 'late_days': 4},
    {'name': 'Yield Industries', 'region': 'Asia', 'on_time': 82, 'defect': 3.3, 'cost': 8, 'late_days': 9},
    {'name': 'Zenith Components', 'region': 'Americas', 'on_time': 89, 'defect': 1.9, 'cost': 4, 'late_days': 5},
    {'name': 'Alpha Suppliers', 'region': 'Europe', 'on_time': 93, 'defect': 0.8, 'cost': 1, 'late_days': 2},
    {'name': 'Beacon Materials', 'region': 'Asia', 'on_time': 78, 'defect': 4.4, 'cost': -9, 'late_days': 13},
    {'name': 'Catalyst Trading', 'region': 'Americas', 'on_time': 86, 'defect': 2.5, 'cost': 6, 'late_days': 7},
    {'name': 'Delta Logistics', 'region': 'Europe', 'on_time': 90, 'defect': 1.5, 'cost': 2, 'late_days': 3},
    {'name': 'Echo Manufacturing', 'region': 'Asia', 'on_time': 81, 'defect': 3.8, 'cost': -7, 'late_days': 11},
    {'name': 'Forge Components', 'region': 'Americas', 'on_time': 87, 'defect': 2.2, 'cost': 5, 'late_days': 5},
    {'name': 'Gateway Suppliers', 'region': 'Europe', 'on_time': 94, 'defect': 0.9, 'cost': 1, 'late_days': 2},
    {'name': 'Horizon Materials', 'region': 'Asia', 'on_time': 85, 'defect': 2.7, 'cost': 6, 'late_days': 6},
    {'name': 'Integral Trading', 'region': 'Americas', 'on_time': 80, 'defect': 4.0, 'cost': -8, 'late_days': 12},
    {'name': 'Jetway Logistics', 'region': 'Europe', 'on_time': 92, 'defect': 1.3, 'cost': 3, 'late_days': 4},
    {'name': 'Kinetic Materials', 'region': 'Asia', 'on_time': 89, 'defect': 2.1, 'cost': 4, 'late_days': 5},
    {'name': 'Lambda Suppliers', 'region': 'Americas', 'on_time': 88, 'defect': 2.4, 'cost': 6, 'late_days': 6},
    {'name': 'Matrix Components', 'region': 'Europe', 'on_time': 91, 'defect': 1.1, 'cost': 2, 'late_days': 2},
    {'name': 'Nexus Trading', 'region': 'Asia', 'on_time': 76, 'defect': 4.7, 'cost': -13, 'late_days': 15},
    {'name': 'Opus Logistics', 'region': 'Americas', 'on_time': 83, 'defect': 3.0, 'cost': 7, 'late_days': 8},
    {'name': 'Prism Suppliers', 'region': 'Europe', 'on_time': 93, 'defect': 0.7, 'cost': 1, 'late_days': 2},
    {'name': 'Quantum Materials', 'region': 'Asia', 'on_time': 79, 'defect': 4.2, 'cost': -6, 'late_days': 12},
]

def calculate_risk_score(supplier):
    score = 0
    if supplier['on_time'] < 80:
        score += 40
    elif supplier['on_time'] < 90:
        score += 20
    elif supplier['on_time'] < 95:
        score += 10
    if supplier['defect'] > 3:
        score += 30
    elif supplier['defect'] > 2:
        score += 15
    elif supplier['defect'] > 1:
        score += 8
    if supplier['cost'] > 10:
        score += 25
    elif supplier['cost'] > 5:
        score += 15
    elif supplier['cost'] > 0:
        score += 5
    if supplier['late_days'] > 10:
        score += 20
    elif supplier['late_days'] > 7:
        score += 10
    return min(score, 100)

def classify_risk(score):
    if score >= 70:
        return 'CRITICAL'
    elif score >= 50:
        return 'HIGH'
    elif score >= 30:
        return 'MEDIUM'
    return 'LOW'

def get_ai_insight(supplier_name, region, risk_level, risk_score, on_time, defect, cost, late_days):
    try:
        prompt = f"""Analyze this supplier comprehensively:
Supplier: {supplier_name}
Region: {region}
Risk Level: {risk_level}
Risk Score: {risk_score}/100
On-Time Delivery: {on_time}%
Defect Rate: {defect}%
Cost Variance: {cost}%
Lead Time Variance: {late_days} days

Provide detailed insights (in 3-4 sentences):
1. Root cause analysis - What is causing the risk?
2. Business impact - How does this affect operations?
3. Recommended actions - What specific steps to take?
4. Timeline - How urgent is this situation?"""
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        return f"Risk Analysis: {supplier_name} requires monitoring. Root cause: Review metrics. Action: Schedule supplier audit. Urgency: High."

@app.route('/analyze', methods=['POST', 'GET'])
def analyze_suppliers():
    results = []
    critical_alerts = []
    
    for supplier in suppliers_data:
        risk_score = calculate_risk_score(supplier)
        risk_level = classify_risk(risk_score)
        ai_insight = get_ai_insight(
            supplier['name'],
            supplier['region'],
            risk_level,
            risk_score,
            supplier['on_time'],
            supplier['defect'],
            supplier['cost'],
            supplier['late_days']
        )
        
        result = {
            'supplier': supplier['name'],
            'region': supplier['region'],
            'risk_score': risk_score,
            'risk_level': risk_level,
            'on_time': supplier['on_time'],
            'defect': supplier['defect'],
            'cost': supplier['cost'],
            'late_days': supplier['late_days'],
            'ai_insight': ai_insight,
            'timestamp': datetime.now().isoformat()
        }
        
        results.append(result)
        
        if risk_level in ['CRITICAL', 'HIGH']:
            critical_alerts.append(result)
    
    return jsonify({
        'status': 'success',
        'total_suppliers': len(results),
        'critical_count': len(critical_alerts),
        'results': results,
        'alerts': critical_alerts
    })

if __name__ == '__main__':
    app.run(debug=True)
