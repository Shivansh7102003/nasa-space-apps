#!/usr/bin/env python3
"""
Test Predictio            if response.status_code == 200:
                result = response.json()
                results.append({
                    'rain_probability': result['rain_percentage'],
                    'confidence_level': result['confidence'],
                    'model_used': result.get('model_used', 'Unknown')
                })
                print(f'   Test {i+1}: ✅ {result["rain_percentage"]}% (Confidence: {result["confidence"]})')
            else:
                print(f'   Test {i+1}: ❌ HTTP {response.status_code}')cy and Confidence Logic
"""

import requests
import json

def test_prediction_consistency():
    """Test that same conditions produce same results"""
    
    print('🧪 Testing Prediction Consistency and Confidence Logic')
    print('=' * 60)
    
    # Test data - same conditions
    test_data = {
        'temperature': 28,
        'humidity': 75, 
        'pressure': 1008,
        'wind_speed': 12,
        'visibility': 6,
        'city': 'Mumbai',
        'weather_condition': 'cloudy'
    }
    
    print('📋 Test Conditions:')
    for key, value in test_data.items():
        print(f'   {key}: {value}')
    print()
    
    # Make multiple requests to check consistency
    print('🔄 Making 5 consecutive predictions with same conditions:')
    results = []
    
    for i in range(5):
        try:
            response = requests.post(
                'http://localhost:8002/predict-rain',
                headers={'Content-Type': 'application/json'},
                json=test_data,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                results.append({
                    'rain_probability': result['rain_percentage'],
                    'confidence_level': result['confidence'],
                    'model_used': result.get('model_used', 'Unknown')
                })
                print(f'   Test {i+1}: ✅ {result["rain_percentage"]}% (Confidence: {result["confidence"]})')
            else:
                print(f'   Test {i+1}: ❌ HTTP {response.status_code}')
                
        except Exception as e:
            print(f'   Test {i+1}: ❌ Error: {e}')
    
    print()
    
    # Analyze results
    if results:
        rain_probabilities = [r['rain_probability'] for r in results]
        confidence_levels = [r['confidence_level'] for r in results]
        
        # Check consistency
        is_consistent = len(set(rain_probabilities)) == 1 and len(set(confidence_levels)) == 1
        
        print('📊 Analysis:')
        print(f'   Rain Probabilities: {rain_probabilities}')
        print(f'   Confidence Levels: {confidence_levels}')
        print(f'   Consistency: {"✅ PASS" if is_consistent else "❌ FAIL"}')
        
        if results:
            prob = rain_probabilities[0]
            conf = confidence_levels[0]
            
            # Test confidence logic
            certainty = abs(prob - 50.0)
            expected_conf = "High" if certainty > 30 else ("Medium" if certainty > 15 else "Low")
            conf_correct = conf == expected_conf
            
            print(f'   Certainty Score: {certainty:.1f}% (distance from 50%)')
            print(f'   Expected Confidence: {expected_conf}')
            print(f'   Actual Confidence: {conf}')  
            print(f'   Confidence Logic: {"✅ PASS" if conf_correct else "❌ FAIL"}')
    
    print()
    
    # Test extreme cases
    print('🎯 Testing Confidence Logic with Extreme Cases:')
    
    extreme_cases = [
        ({'humidity': 95, 'pressure': 990, 'wind_speed': 25}, 'High rain probability → High confidence'),
        ({'humidity': 15, 'pressure': 1025, 'wind_speed': 2}, 'Low rain probability → High confidence'),
        ({'humidity': 55, 'pressure': 1013, 'wind_speed': 8}, 'Medium rain probability → Lower confidence')
    ]
    
    for case_data, description in extreme_cases:
        test_case = test_data.copy()
        test_case.update(case_data)
        
        try:
            response = requests.post(
                'http://localhost:8002/predict-rain',
                headers={'Content-Type': 'application/json'},
                json=test_case,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                prob = result['rain_percentage']
                conf = result['confidence']
                certainty = abs(prob - 50.0)
                
                print(f'   {description}: ✅')
                print(f'      Probability: {prob}% | Confidence: {conf} | Certainty: {certainty:.1f}%')
            else:
                print(f'   {description}: ❌ HTTP {response.status_code}')
                
        except Exception as e:
            print(f'   {description}: ❌ Error: {e}')
    
    print()
    print('🏁 Test Complete!')

if __name__ == "__main__":
    test_prediction_consistency()