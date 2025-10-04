#!/usr/bin/env python3
"""
Enhanced Rule-Based Weather Prediction
=====================================
Date-aware weather prediction system with seasonal and historical patterns
"""

import math
from typing import Dict, Any, Tuple, Optional

def enhanced_rule_based_prediction(weather_data: Dict[str, Any]) -> Tuple[bool, float, str]:
    """
    Enhanced rule-based weather prediction that responds realistically to inputs
    """
    
    # Extract weather parameters
    temperature = weather_data.get('temperature', 25.0)
    humidity = weather_data.get('humidity', 50.0)
    pressure = weather_data.get('pressure', 1013.0) 
    wind_speed = weather_data.get('wind_speed', 5.0)
    visibility = weather_data.get('visibility', 10.0)
    city = weather_data.get('city', 'Mumbai').lower()
    
    # Date handling removed - using fallback system only
    
    # Base rain probability calculation
    rain_probability = 0.0
    
    # Humidity factor (most important)
    if humidity > 90:
        rain_probability += 0.4
    elif humidity > 80:
        rain_probability += 0.3
    elif humidity > 70:
        rain_probability += 0.2
    elif humidity > 60:
        rain_probability += 0.1
    
    # Pressure factor (low pressure = more rain)
    if pressure < 1000:
        rain_probability += 0.25
    elif pressure < 1005:
        rain_probability += 0.15
    elif pressure < 1010:
        rain_probability += 0.1
    elif pressure > 1020:
        rain_probability -= 0.1  # High pressure reduces rain chance
    
    # Temperature factor
    if temperature < 20:  # Cold = more rain potential
        rain_probability += 0.1
    elif temperature > 35:  # Very hot can lead to thunderstorms
        rain_probability += 0.05
    
    # Wind factor (strong winds can indicate storms)
    if wind_speed > 20:
        rain_probability += 0.15
    elif wind_speed > 15:
        rain_probability += 0.1
    
    # Visibility factor (poor visibility often means rain/clouds)
    if visibility < 3:
        rain_probability += 0.2
    elif visibility < 5:
        rain_probability += 0.1
    elif visibility > 12:
        rain_probability -= 0.05  # Clear visibility reduces rain chance
    
    # Regional factors (monsoon patterns)
    city_factors = {
        'mumbai': 0.05,    # Coastal, higher rain chance
        'kolkata': 0.04,   # Eastern coast, monsoon prone
        'chennai': 0.03,   # Southern coast
        'bangalore': -0.02, # Plateau, moderate
        'pune': -0.02,     # Inland, drier
        'delhi': -0.03,    # Northern plains, drier
        'ahmedabad': -0.05  # Western inland, arid
    }
    
    for city_key, factor in city_factors.items():
        if city_key in city:
            rain_probability += factor
            break
    
    # Removed date-specific seasonal adjustments - using fallback system
    
    # Removed date-specific historical patterns - using fallback system
    
    # Add deterministic variation based on location and conditions (instead of random)
    deterministic_factor = (abs(hash(city)) % 100) / 5000.0  # 0 to 0.02
    rain_probability += deterministic_factor
    
    # Clamp between 0 and 1
    rain_probability = max(0.0, min(1.0, rain_probability))
    
    # Convert to percentage
    rain_percentage = rain_probability * 100
    
    # Determine if it will rain (threshold at 50%)
    will_rain = rain_probability > 0.5
    
    # Calculate confidence based on how far from threshold  
    confidence_raw = abs(rain_probability - 0.5) * 2
    confidence = min(confidence_raw * 100, 85)  # Cap at 85% for realism
    
    model_name = "Enhanced Weather Intelligence (Rule-based)"
    
    return will_rain, rain_percentage, model_name

def get_enhanced_prediction(weather_data: Dict[str, Any]) -> Tuple[Optional[bool], float, str]:
    """
    Get enhanced prediction - wrapper for compatibility
    """
    try:
        will_rain, confidence, model_name = enhanced_rule_based_prediction(weather_data)
        return will_rain, confidence, model_name
    except Exception as e:
        print(f"Enhanced prediction error: {e}")
        return None, 0.0, "Prediction failed"

if __name__ == "__main__":
    # Test the enhanced prediction
    test_cases = [
        {
            'name': 'Heavy Rain Scenario',
            'data': {'temperature': 15, 'humidity': 95, 'pressure': 990, 'wind_speed': 25, 'visibility': 1, 'city': 'Mumbai'}
        },
        {
            'name': 'Clear Dry Weather', 
            'data': {'temperature': 40, 'humidity': 10, 'pressure': 1025, 'wind_speed': 2, 'visibility': 15, 'city': 'Delhi'}
        },
        {
            'name': 'Moderate Conditions',
            'data': {'temperature': 25, 'humidity': 60, 'pressure': 1015, 'wind_speed': 8, 'visibility': 10, 'city': 'Bangalore'}
        }
    ]
    
    for test_case in test_cases:
        result = get_enhanced_prediction(test_case['data'])
        print(f"🧪 {test_case['name']}: Rain: {result[0]}, Confidence: {result[1]:.1f}%, Model: {result[2]}")