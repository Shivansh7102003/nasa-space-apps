#!/usr/bin/env python3
"""
Test BharatBench ML predictions directly
"""
from bharatbench_ml_integration import initialize_bharatbench_ml, get_bharatbench_prediction
import numpy as np

print("🧪 Testing BharatBench ML Directly")
print("=" * 40)

# Initialize
success = initialize_bharatbench_ml()
print(f"ML Initialization: {'✅ Success' if success else '❌ Failed'}")

if success:
    test_cases = [
        {
            'name': 'Very Dry Conditions',
            'data': {
                'temperature': 40, 'humidity': 10, 'wind_speed': 2, 
                'city': 'Delhi', 'pressure': 1025, 'visibility': 15, 
                'weather_condition': 'clear'
            }
        },
        {
            'name': 'Very Wet Conditions', 
            'data': {
                'temperature': 15, 'humidity': 95, 'wind_speed': 25,
                'city': 'Mumbai', 'pressure': 985, 'visibility': 2,
                'weather_condition': 'rain'
            }
        },
        {
            'name': 'Moderate Conditions',
            'data': {
                'temperature': 25, 'humidity': 60, 'wind_speed': 8,
                'city': 'Bangalore', 'pressure': 1015, 'visibility': 10,
                'weather_condition': 'cloudy'  
            }
        }
    ]
    
    for test in test_cases:
        print(f"\n🔬 {test['name']}:")
        print(f"   Input: {test['data']}")
        
        will_rain, rain_pct, model = get_bharatbench_prediction(test['data'])
        
        if will_rain is not None:
            print(f"   Result: {rain_pct:.1f}% chance of rain")
            print(f"   Binary: {'Will rain' if will_rain else 'No rain'}")
            print(f"   Model: {model}")
        else:
            print(f"   ❌ Prediction failed: {model}")

else:
    print("❌ Cannot test - ML system failed to initialize")