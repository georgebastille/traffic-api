#!/usr/bin/env python3
"""
Example Usage Script for Traffic Checker

This script demonstrates how to use the TrafficChecker class
programmatically instead of via command line.

Run with: uv run example.py
"""

import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from traffic_checker import TrafficChecker


def example_usage():
    """Demonstrate various ways to use the TrafficChecker."""

    # Load environment variables
    load_dotenv()

    # Get API key
    api_key = os.getenv('GOOGLE_MAPS_API_KEY')
    if not api_key:
        print("Error: Please set GOOGLE_MAPS_API_KEY in your .env file")
        print("Copy .env.example to .env and add your API key")
        return

    # Initialize the traffic checker
    checker = TrafficChecker(api_key)

    # Example addresses
    examples = [
        {
            'name': 'Silicon Valley Tech Companies',
            'origin': '1600 Amphitheatre Parkway, Mountain View, CA',
            'destination': '1 Hacker Way, Menlo Park, CA'
        },
        {
            'name': 'NYC Manhattan to Brooklyn',
            'origin': 'Times Square, New York, NY',
            'destination': 'Brooklyn Bridge, Brooklyn, NY'
        },
        {
            'name': 'Los Angeles Airport to Hollywood',
            'origin': 'Los Angeles International Airport, CA',
            'destination': 'Hollywood Walk of Fame, CA'
        }
    ]

    print("TRAFFIC CHECKER EXAMPLES")
    print("=" * 50)

    for i, example in enumerate(examples, 1):
        print(f"\nExample {i}: {example['name']}")
        print("-" * 30)

        # Get travel time for current conditions
        result = checker.get_travel_time(
            origin=example['origin'],
            destination=example['destination']
        )

        if result['status'] == 'OK':
            # Print compact results
            print(f"Route: {example['origin']} → {example['destination']}")
            print(f"Distance: {result['distance']['text']}")
            print(f"Without Traffic: {result['duration_without_traffic']['text']}")
            print(f"With Traffic: {result['duration_with_traffic']['text']}")

            if result['traffic_delay']['seconds'] > 0:
                print(f"Traffic Delay: {result['traffic_delay']['text']}")
                percentage = (result['traffic_delay']['seconds'] /
                            result['duration_without_traffic']['value']) * 100
                print(f"Delay Percentage: {percentage:.1f}%")
            else:
                print("Traffic Delay: No delay")
        else:
            print(f"Error: {result['error']}")

    # Demonstrate different traffic models
    print("\n\nTRAFFIC MODEL COMPARISON")
    print("=" * 50)

    test_route = {
        'origin': '1600 Amphitheatre Parkway, Mountain View, CA',
        'destination': '1 Hacker Way, Menlo Park, CA'
    }

    traffic_models = ['best_guess', 'optimistic', 'pessimistic']

    print(f"Route: {test_route['origin']} → {test_route['destination']}")
    print()

    for model in traffic_models:
        result = checker.get_travel_time(
            origin=test_route['origin'],
            destination=test_route['destination'],
            traffic_model=model
        )

        if result['status'] == 'OK':
            print(f"{model.title():>12}: {result['duration_with_traffic']['text']} "
                  f"(+{result['traffic_delay']['text']})")
        else:
            print(f"{model.title():>12}: Error - {result['error']}")

    # Demonstrate future departure time
    print("\n\nFUTURE DEPARTURE TIME EXAMPLE")
    print("=" * 50)

    # Check traffic for tomorrow at 8 AM
    tomorrow_8am = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0) + timedelta(days=1)

    result = checker.get_travel_time(
        origin=test_route['origin'],
        destination=test_route['destination'],
        departure_time=tomorrow_8am
    )

    if result['status'] == 'OK':
        print(f"Departure: {result['departure_time']}")
        print(f"Without Traffic: {result['duration_without_traffic']['text']}")
        print(f"With Traffic: {result['duration_with_traffic']['text']}")
        print(f"Expected Delay: {result['traffic_delay']['text']}")
    else:
        print(f"Error: {result['error']}")


def batch_analysis():
    """Example of analyzing multiple routes at once."""

    load_dotenv()
    api_key = os.getenv('GOOGLE_MAPS_API_KEY')

    if not api_key:
        print("API key required for batch analysis")
        return

    checker = TrafficChecker(api_key)

    # Common commute routes (you can customize these)
    commute_routes = [
        ('Home', 'San Jose, CA', 'Palo Alto, CA'),
        ('Commute 1', 'Oakland, CA', 'San Francisco, CA'),
        ('Commute 2', 'Santa Clara, CA', 'Mountain View, CA'),
    ]

    print("\nBATCH ROUTE ANALYSIS")
    print("=" * 50)

    results = []

    for name, origin, destination in commute_routes:
        result = checker.get_travel_time(origin, destination)
        results.append((name, result))

        if result['status'] == 'OK':
            delay_minutes = result['traffic_delay']['seconds'] / 60
            print(f"{name:>12}: {result['duration_with_traffic']['text']} "
                  f"(+{delay_minutes:.0f} min delay)")
        else:
            print(f"{name:>12}: Error")

    # Find route with worst traffic
    valid_results = [(name, res) for name, res in results if res['status'] == 'OK']
    if valid_results:
        worst_traffic = max(valid_results,
                          key=lambda x: x[1]['traffic_delay']['seconds'])
        print(f"\nWorst Traffic: {worst_traffic[0]} "
              f"({worst_traffic[1]['traffic_delay']['text']} delay)")


if __name__ == "__main__":
    example_usage()
    batch_analysis()
