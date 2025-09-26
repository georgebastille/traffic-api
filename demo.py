#!/usr/bin/env python3
"""
Demo Script for Traffic API

This script demonstrates the capabilities of the traffic-api package
without requiring a real API key. It shows how to use the TrafficChecker
class and handle various scenarios.

Run with: uv run demo.py
"""

import os
from datetime import datetime, timedelta
from traffic_checker import TrafficChecker


def demo_without_api_key():
    """Show what happens when no API key is provided."""
    print("=== Demo: No API Key ===")
    print("This shows what happens when you don't provide an API key:\n")

    try:
        checker = TrafficChecker("")  # Empty API key
        result = checker.get_travel_time(
            "Mountain View, CA",
            "Palo Alto, CA"
        )
        print(f"Status: {result['status']}")
        if result['status'] == 'ERROR':
            print(f"Error: {result['error']}")
    except Exception as e:
        print(f"Exception caught: {e}")
    print()


def demo_mock_usage():
    """Show how the package would work with a valid API key."""
    print("=== Demo: Expected Usage (Mock) ===")
    print("This shows what the output would look like with a valid API key:\n")

    # Mock result that would come from Google Maps API
    mock_result = {
        'status': 'OK',
        'origin': '1600 Amphitheatre Parkway, Mountain View, CA, USA',
        'destination': '1 Hacker Way, Menlo Park, CA, USA',
        'distance': {'text': '11.2 mi', 'value': 18023},
        'duration_without_traffic': {'text': '19 mins', 'value': 1140},
        'duration_with_traffic': {'text': '32 mins', 'value': 1920},
        'traffic_delay': {
            'seconds': 780,
            'text': '13 minutes delay'
        },
        'departure_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }

    # Create a checker instance (would need real API key)
    print("TrafficChecker initialized with API key")
    print("Getting travel time data...\n")

    # Simulate the formatted output
    print("=" * 60)
    print("TRAFFIC COMPARISON RESULTS")
    print("=" * 60)
    print(f"Origin: {mock_result['origin']}")
    print(f"Destination: {mock_result['destination']}")
    print(f"Distance: {mock_result['distance']['text']}")
    print(f"Departure Time: {mock_result['departure_time']}")
    print()
    print("TRAVEL TIMES:")
    print(f"  Without Traffic: {mock_result['duration_without_traffic']['text']}")
    print(f"  With Traffic:    {mock_result['duration_with_traffic']['text']}")
    print()
    print("TRAFFIC IMPACT:")
    print(f"  Extra Time Due to Traffic: {mock_result['traffic_delay']['text']}")
    percentage_increase = (mock_result['traffic_delay']['seconds'] /
                          mock_result['duration_without_traffic']['value']) * 100
    print(f"  Percentage Increase: {percentage_increase:.1f}%")
    print("=" * 60)
    print()


def demo_command_line_examples():
    """Show command line usage examples."""
    print("=== Demo: Command Line Usage Examples ===")
    print("Here are various ways to use this tool from the command line:\n")

    examples = [
        {
            'description': 'Basic usage with uv run:',
            'command': 'uv run traffic_checker.py "San Francisco, CA" "San Jose, CA"'
        },
        {
            'description': 'Using the console script:',
            'command': 'uv run traffic-checker "Origin Address" "Destination Address"'
        },
        {
            'description': 'With pessimistic traffic model:',
            'command': 'uv run traffic-checker "Home" "Work" --traffic-model pessimistic'
        },
        {
            'description': 'Providing API key via command line:',
            'command': 'uv run traffic-checker "A" "B" --api-key YOUR_API_KEY_HERE'
        },
        {
            'description': 'With environment variable:',
            'command': 'export GOOGLE_MAPS_API_KEY=your_key\nuv run traffic-checker "A" "B"'
        },
        {
            'description': 'Using .env file (recommended):',
            'command': 'echo "GOOGLE_MAPS_API_KEY=your_key" > .env\nuv run traffic-checker "A" "B"'
        }
    ]

    for i, example in enumerate(examples, 1):
        print(f"{i}. {example['description']}")
        print(f"   {example['command']}")
        print()


def demo_programmatic_usage():
    """Show how to use the package programmatically."""
    print("=== Demo: Programmatic Usage ===")
    print("Here's how you would use the package in your own Python code:\n")

    code_example = '''
from traffic_api import TrafficChecker
import os

# Initialize with API key
api_key = os.getenv('GOOGLE_MAPS_API_KEY')
checker = TrafficChecker(api_key)

# Get travel time comparison
result = checker.get_travel_time(
    origin="Mountain View, CA",
    destination="Palo Alto, CA",
    traffic_model="best_guess"
)

# Handle the result
if result['status'] == 'OK':
    print(f"Distance: {result['distance']['text']}")
    print(f"Without traffic: {result['duration_without_traffic']['text']}")
    print(f"With traffic: {result['duration_with_traffic']['text']}")
    print(f"Traffic delay: {result['traffic_delay']['text']}")
else:
    print(f"Error: {result['error']}")
'''

    print("Python code example:")
    print(code_example)


def demo_setup_instructions():
    """Show setup instructions."""
    print("=== Demo: Setup Instructions ===")
    print("To actually use this tool, follow these steps:\n")

    steps = [
        "1. Get a Google Maps API Key:",
        "   - Go to https://console.developers.google.com/",
        "   - Create a new project or select existing",
        "   - Enable the 'Distance Matrix API'",
        "   - Create credentials (API key)",
        "",
        "2. Install the project:",
        "   uv sync",
        "",
        "3. Set up your API key (choose one):",
        "   Option A: Environment variable",
        "   export GOOGLE_MAPS_API_KEY='your_key_here'",
        "",
        "   Option B: .env file (recommended)",
        "   echo 'GOOGLE_MAPS_API_KEY=your_key_here' > .env",
        "",
        "   Option C: Command line argument",
        "   --api-key your_key_here",
        "",
        "4. Run the tool:",
        "   uv run traffic-checker 'Origin Address' 'Destination Address'",
        "",
        "5. Optional: Install development dependencies:",
        "   uv sync --extra dev"
    ]

    for step in steps:
        print(step)
    print()


def main():
    """Run all demo functions."""
    print("🚗 TRAFFIC API DEMO 🚗")
    print("=" * 50)
    print("Welcome to the Traffic API demonstration!")
    print("This shows you how to use the Google Maps travel time comparison tool.")
    print("=" * 50)
    print()

    demo_setup_instructions()
    demo_without_api_key()
    demo_mock_usage()
    demo_command_line_examples()
    demo_programmatic_usage()

    print("=== Demo Complete ===")
    print("For more information, check out:")
    print("- README.md for detailed documentation")
    print("- example.py for more code examples")
    print("- traffic_checker.py for the main implementation")
    print()
    print("Happy coding! 🎉")


if __name__ == "__main__":
    main()
