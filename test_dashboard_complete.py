#!/usr/bin/env python3
"""
Test Dashboard with Default Location
"""

import requests
import json

def test_default_location_prediction():
    """Test prediction with Mumbai default location"""
    
    print('🔍 Testing Dashboard with Default Location (Mumbai)')
    print('=' * 60)
    
    # Mumbai coordinates (default location)
    mumbai_data = {
        'temperature': 28,
        'humidity': 75, 
        'pressure': 1008,
        'wind_speed': 12,
        'visibility': 8,
        'city': 'Mumbai',
        'weather_condition': 'cloudy'
    }
    
    try:
        print('📡 Testing Mumbai prediction...')
        response = requests.post(
            'http://localhost:8002/predict-rain',
            headers={'Content-Type': 'application/json'},
            json=mumbai_data,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print('✅ Mumbai Prediction Success:')
            print(f'   🌧️ Rain Probability: {result["rain_percentage"]}%')
            print(f'   📊 Confidence: {result["confidence"]}')
            print(f'   🤖 Model: {result["model_used"]}')
            print(f'   📍 Location: {result["weather_summary"]["location"]}')
            
            # Test dashboard page access
            print('\n📱 Testing Dashboard Page...')
            dashboard_response = requests.get('http://localhost:8002/dashboard', timeout=10)
            
            if dashboard_response.status_code == 200:
                print('✅ Dashboard accessible')
                
                # Test JavaScript file
                js_response = requests.get('http://localhost:8002/enhanced_dashboard_script.js', timeout=10)
                if js_response.status_code == 200:
                    print('✅ JavaScript file accessible')
                    print(f'   📄 Size: {len(js_response.text)} characters')
                else:
                    print(f'❌ JavaScript file error: {js_response.status_code}')
            else:
                print(f'❌ Dashboard error: {dashboard_response.status_code}')
        else:
            print(f'❌ Prediction API Error: {response.status_code}')
            print(f'   Response: {response.text}')
            
    except Exception as e:
        print(f'❌ Test Error: {e}')

def test_various_locations():
    """Test predictions for different Indian cities"""
    
    print('\n🌍 Testing Various Indian Locations')
    print('=' * 50)
    
    cities = [
        {'name': 'Delhi', 'temp': 25, 'humidity': 60},
        {'name': 'Bangalore', 'temp': 22, 'humidity': 70},
        {'name': 'Chennai', 'temp': 32, 'humidity': 80},
        {'name': 'Kolkata', 'temp': 30, 'humidity': 85}
    ]
    
    for city_info in cities:
        city_data = {
            'temperature': city_info['temp'],
            'humidity': city_info['humidity'],
            'pressure': 1010,
            'wind_speed': 8,
            'visibility': 7,
            'city': city_info['name'],
            'weather_condition': 'clouds'
        }
        
        try:
            response = requests.post(
                'http://localhost:8002/predict-rain',
                headers={'Content-Type': 'application/json'},
                json=city_data,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f'✅ {city_info["name"]}: {result["rain_percentage"]}% ({result["confidence"]} confidence)')
            else:
                print(f'❌ {city_info["name"]}: HTTP {response.status_code}')
                
        except Exception as e:
            print(f'❌ {city_info["name"]}: {e}')

if __name__ == '__main__':
    test_default_location_prediction()
    test_various_locations()