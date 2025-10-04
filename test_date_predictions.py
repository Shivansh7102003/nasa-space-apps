#!/usr/bin/env python3
"""
Test Date-Based Predictions
"""

from enhanced_prediction import get_enhanced_prediction

def test_date_predictions():
    """Test predictions for different dates"""
    
    print('🧪 Testing Date-Based Weather Predictions')
    print('=' * 50)
    
    # Base weather conditions
    base_conditions = {
        'temperature': 25, 
        'humidity': 70, 
        'pressure': 1013, 
        'wind_speed': 10, 
        'visibility': 8, 
        'city': 'Mumbai'
    }
    
    # Test different dates
    test_dates = [
        ('Today (Current)', None),
        ('Monsoon Peak (2025-07-15)', '2025-07-15'),
        ('Winter Season (2025-01-15)', '2025-01-15'), 
        ('Summer Heat (2025-05-15)', '2025-05-15'),
        ('Post-Monsoon (2025-10-15)', '2025-10-15'),
        ('Future Prediction (2025-12-25)', '2025-12-25')
    ]
    
    for name, date_str in test_dates:
        conditions = base_conditions.copy()
        if date_str:
            conditions['prediction_date'] = date_str
            
        result = get_enhanced_prediction(conditions)
        
        if result[0] is not None:
            rain_status = 'YES' if result[0] else 'NO'
            print(f'📅 {name}:')
            print(f'   🌧️  Rain Expected: {rain_status} ({result[1]:.1f}% confidence)')
            print(f'   🤖 Model: {result[2]}')
        else:
            print(f'❌ {name}: Prediction failed')
        print()

if __name__ == "__main__":
    test_date_predictions()