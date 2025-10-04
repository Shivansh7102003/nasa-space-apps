"""
Simple Test for Core Dashboard Functionality
"""
import requests
import json
import time

def test_core_dashboard():
    """Test the core dashboard functionality"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing Core NASA Weather Dashboard")
    print("=" * 45)
    
    # Test 1: Health Check
    print("\n1. Testing Server Health...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            health = response.json()
            print(f"   ✅ Server healthy: {health.get('service')}")
            print(f"   📊 Accuracy: {health.get('accuracy')}")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"   🚨 Health check error: {e}")
        return False
    
    # Test 2: Dashboard Access
    print("\n2. Testing Dashboard Access...")
    try:
        response = requests.get(f"{base_url}/dashboard", timeout=5)
        if response.status_code == 200:
            print("   ✅ Dashboard accessible")
        else:
            print(f"   ❌ Dashboard failed: {response.status_code}")
    except Exception as e:
        print(f"   🚨 Dashboard error: {e}")
    
    # Test 3: Dashboard Configuration
    print("\n3. Testing Dashboard Configuration...")
    try:
        response = requests.get(f"{base_url}/dashboard-config", timeout=5)
        if response.status_code == 200:
            config = response.json()
            variables = len(config.get('weather_variables', []))
            locations = len(config.get('default_locations', []))
            print(f"   ✅ Config loaded: {variables} variables, {locations} locations")
        else:
            print(f"   ❌ Config failed: {response.status_code}")
    except Exception as e:
        print(f"   🚨 Config error: {e}")
    
    # Test 4: Weather Prediction
    print("\n4. Testing Weather Prediction...")
    try:
        test_data = {
            "temperature": 28.5,
            "humidity": 75.0,
            "pressure": 1012.0,
            "wind_speed": 8.0,
            "visibility": 12.0,
            "city": "Mumbai",
            "weather_condition": "partly cloudy"
        }
        
        response = requests.post(
            f"{base_url}/predict-rain",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            rain_pct = data.get('rain_percentage', 0)
            model = data.get('model_used', 'Unknown')
            confidence = data.get('confidence', 'Unknown')
            print(f"   ✅ Prediction: {rain_pct}% rain")
            print(f"   🤖 Model: {model} (Confidence: {confidence})")
        else:
            print(f"   ❌ Prediction failed: {response.status_code}")
    except Exception as e:
        print(f"   🚨 Prediction error: {e}")
    
    # Test 5: Statistical Analysis
    print("\n5. Testing Statistical Analysis...")
    try:
        test_data = {
            "location": {"lat": 19.0760, "lng": 72.8777},
            "variables": {
                "temperature": True,
                "precipitation": True
            },
            "thresholds": {
                "temperature": 35,
                "precipitation": 5
            }
        }
        
        response = requests.post(
            f"{base_url}/analyze-statistics",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            stats_count = len(data.get('statistics', {}))
            probs_count = len(data.get('probabilities', {}))
            print(f"   ✅ Analysis complete: {stats_count} stats, {probs_count} probabilities")
        else:
            print(f"   ❌ Analysis failed: {response.status_code}")
    except Exception as e:
        print(f"   🚨 Analysis error: {e}")
    
    print("\n" + "=" * 45)
    print("🎯 Core Dashboard Testing Complete!")
    print("🌐 Access: http://localhost:8000/dashboard")
    print("=" * 45)
    
    return True

if __name__ == "__main__":
    # Wait a moment for server to be ready
    time.sleep(2)
    test_core_dashboard()