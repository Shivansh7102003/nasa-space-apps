#!/usr/bin/env python3
"""
Server Management Script
Handles starting/stopping the NASA Weather Dashboard server
"""

import subprocess
import sys
import time
import requests
import psutil
import os

def find_server_processes():
    """Find Python processes using port 8002"""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if proc.info['name'] == 'python.exe' or proc.info['name'] == 'python':
                cmdline = ' '.join(proc.info['cmdline'] or [])
                if 'simple_weather_server.py' in cmdline:
                    processes.append(proc.info['pid'])
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return processes

def check_port_availability():
    """Check if port 8002 is available"""
    try:
        response = requests.get('http://localhost:8002/health', timeout=2)
        return response.status_code == 200
    except:
        return False

def stop_server():
    """Stop any existing server processes"""
    print('🛑 Stopping existing server processes...')
    
    processes = find_server_processes()
    if not processes:
        print('✅ No existing server processes found')
        return True
    
    for pid in processes:
        try:
            subprocess.run(['taskkill', '/F', '/PID', str(pid)], 
                         capture_output=True, check=True)
            print(f'✅ Stopped process {pid}')
        except subprocess.CalledProcessError:
            print(f'❌ Failed to stop process {pid}')
    
    # Wait a moment for cleanup
    time.sleep(2)
    return True

def start_server():
    """Start the weather server"""
    print('🚀 Starting NASA Weather Dashboard server...')
    
    # Ensure we're in the right directory
    os.chdir(r'D:\nasa apps')
    
    # Start server in background
    try:
        process = subprocess.Popen([
            r'D:\nasa apps\.venv\Scripts\python.exe',
            'simple_weather_server.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for startup
        time.sleep(3)
        
        # Check if server is running
        if check_port_availability():
            print('✅ Server started successfully!')
            print('🌍 Dashboard available at: http://localhost:8002/dashboard')
            return process.pid
        else:
            print('❌ Server failed to start properly')
            return None
            
    except Exception as e:
        print(f'❌ Failed to start server: {e}')
        return None

def restart_server():
    """Restart the server (stop + start)"""
    print('🔄 Restarting NASA Weather Dashboard...')
    stop_server()
    return start_server()

def server_status():
    """Check server status"""
    if check_port_availability():
        processes = find_server_processes()
        print('✅ Server is running')
        print(f'📊 Process IDs: {processes}')
        print('🌍 Dashboard: http://localhost:8002/dashboard')
        return True
    else:
        print('❌ Server is not running')
        return False

def main():
    if len(sys.argv) < 2:
        print('NASA Weather Dashboard Server Management')
        print('=' * 50)
        print('Usage: python server_manager.py [command]')
        print()
        print('Commands:')
        print('  start    - Start the server')
        print('  stop     - Stop the server')
        print('  restart  - Restart the server')
        print('  status   - Check server status')
        return
    
    command = sys.argv[1].lower()
    
    if command == 'start':
        start_server()
    elif command == 'stop':
        stop_server()
    elif command == 'restart':
        restart_server()
    elif command == 'status':
        server_status()
    else:
        print(f'❌ Unknown command: {command}')

if __name__ == '__main__':
    main()