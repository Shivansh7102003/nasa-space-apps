#!/usr/bin/env python3
"""
Test script to verify date-based predictions
"""
from enhanced_prediction import enhanced_rule_based_prediction

# Test data - same conditions, different dates
test_conditions = {
    'temperature': 25,
    'humidity': 70,
    'pressure': 1013,
    'wind_speed': 10,
    'visibility': 8,
    'city': 'Mumbai'
}

dates_to_test = [
    ('2025-07-15', 'Monsoon (July)'),
    ('2025-08-15', 'Peak Monsoon (August)'),
    ('2025-12-15', 'Winter (December)'),
    ('2025-05-15', 'Pre-monsoon (May)'),
    ('2025-03-15', 'Summer (March)'),
    ('2025-10-15', 'Post-monsoon (October)')
]

print("🧪 Testing Date-Based Rain Predictions")
print("=" * 50)
print(f"Base conditions: {test_conditions}")
print()

for date_str, season_name in dates_to_test:
    test_data = test_conditions.copy()
    test_data['prediction_date'] = date_str
    
    will_rain, rain_prob, model = enhanced_rule_based_prediction(test_data)
    
    print(f"{season_name:20} ({date_str}): {rain_prob:.1f}% - {'Will rain' if will_rain else 'No rain'}")

print()
print("Expected pattern:")
print("- Monsoon season (Jul/Aug) should have HIGHEST probability")
print("- Winter (Dec) should have LOWEST probability") 
print("- Pre-monsoon (May) should be medium-high")
print("- Summer (Mar) should be low-medium")