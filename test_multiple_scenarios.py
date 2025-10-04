#!/usr/bin/env python3
"""
Test Multiple Weather Scenarios for Consistency
"""

import requests
import json

def test_multiple_scenarios():
    """Test consistency across different cities and conditions"""
    
    print('🌍 Testing Multiple Weather Scenarios for Consistency')
    print('=' * 60)
    
    # Test scenarios
    scenarios = [
        {
            'name': 'Mumbai Monsoon',
            'data': {
                'temperature': 28,
                'humidity': 85,
                'pressure': 995,
                'wind_speed': 20,
                'visibility': 4,
                'city': 'Mumbai',
                'weather_condition': 'rain'
            }
        },
        {
            'name': 'Delhi Winter',
            'data': {
                'temperature': 15,
                'humidity': 40,
                'pressure': 1020,
                'wind_speed': 5,
                'visibility': 10,
                'city': 'Delhi',
                'weather_condition': 'clear'
            }
        },
        {
            'name': 'Bangalore Cloudy',
            'data': {
                'temperature': 22,
                'humidity': 70,
                'pressure': 1010,
                'wind_speed': 8,
                'visibility': 8,
                'city': 'Bangalore',
                'weather_condition': 'cloudy'
            }
        },
        {
            'name': 'Chennai Hot',
            'data': {
                'temperature': 35,
                'humidity': 60,
                'pressure': 1008,
                'wind_speed': 12,
                'visibility': 7,
                'city': 'Chennai',
                'weather_condition': 'clear'
            }
        }
    ]
    
    all_consistent = True
    
    for scenario in scenarios:
        print(f'\n🔬 Testing: {scenario["name"]}')
        print('-' * 30)
        
        # Test same scenario 3 times
        results = []
        for i in range(3):
            try:
                response = requests.post(
                    'http://localhost:8002/predict-rain',
                    headers={'Content-Type': 'application/json'},
                    json=scenario['data'],
                    timeout=10
                )
                
                if response.status_code == 200:
                    result = response.json()
                    results.append({
                        'probability': result['rain_percentage'],
                        'confidence': result['confidence']
                    })
                    print(f'   Run {i+1}: {result["rain_percentage"]}% ({result["confidence"]} confidence)')
                else:
                    print(f'   Run {i+1}: ❌ HTTP {response.status_code}')
                    all_consistent = False
                    
            except Exception as e:
                print(f'   Run {i+1}: ❌ Error: {e}')
                all_consistent = False
        
        # Check consistency
        if results and len(results) == 3:
            probabilities = [r['probability'] for r in results]
            confidences = [r['confidence'] for r in results]
            
            prob_consistent = len(set(probabilities)) == 1
            conf_consistent = len(set(confidences)) == 1
            
            if prob_consistent and conf_consistent:
                print(f'   ✅ Consistent: {probabilities[0]}% ({confidences[0]})')
            else:
                print(f'   ❌ Inconsistent: Probs={probabilities}, Confs={confidences}')
                all_consistent = False
        else:
            all_consistent = False
    
    print(f'\n🏆 Overall Result: {"✅ ALL SCENARIOS CONSISTENT" if all_consistent else "❌ INCONSISTENCIES FOUND"}')

if __name__ == '__main__':
    test_multiple_scenarios()