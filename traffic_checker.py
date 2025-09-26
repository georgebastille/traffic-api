#!/usr/bin/env python3
"""
Traffic Checker Script

This script uses the Google Maps Distance Matrix API to compare travel times
between two addresses with and without traffic.

Requirements:
- Google Maps API key with Distance Matrix API enabled
- googlemaps and python-dotenv packages (managed via uv)

Usage:
    uv run traffic_checker.py "Origin Address" "Destination Address"
    # Or: uv run traffic-checker "Origin Address" "Destination Address"
"""

import os
import sys
import argparse
import googlemaps
from datetime import datetime
from dotenv import load_dotenv


class TrafficChecker:
    def __init__(self, api_key):
        """Initialize the TrafficChecker with Google Maps API key."""
        self.gmaps = googlemaps.Client(key=api_key)

    def get_travel_time(self, origin, destination, departure_time=None, traffic_model='pessimistic'):
        """
        Get travel time between two addresses.

        Args:
            origin (str): Starting address
            destination (str): Destination address
            departure_time (datetime, optional): When to depart. Defaults to now.
            traffic_model (str): Traffic model - 'best_guess', 'pessimistic', 'optimistic'

        Returns:
            dict: Travel time information
        """
        try:
            if departure_time is None:
                departure_time = datetime.now()

            # Get distance matrix with traffic
            result_with_traffic = self.gmaps.distance_matrix(
                origins=[origin],
                destinations=[destination],
                mode="driving",
                departure_time=departure_time,
                traffic_model=traffic_model
            )

            # Get distance matrix without traffic (using avoid traffic option isn't available,
            # so we'll use a different approach - getting duration vs duration_in_traffic)
            result_without_traffic = self.gmaps.distance_matrix(
                origins=[origin],
                destinations=[destination],
                mode="driving"
            )

            # Extract data from results
            if (result_with_traffic['rows'][0]['elements'][0]['status'] == 'OK' and
                result_without_traffic['rows'][0]['elements'][0]['status'] == 'OK'):

                element_with_traffic = result_with_traffic['rows'][0]['elements'][0]
                element_without_traffic = result_without_traffic['rows'][0]['elements'][0]

                # Duration in traffic (current conditions)
                duration_with_traffic = element_with_traffic.get('duration_in_traffic',
                                                               element_with_traffic['duration'])

                # Standard duration (without traffic)
                duration_without_traffic = element_without_traffic['duration']

                return {
                    'status': 'OK',
                    'origin': origin,
                    'destination': destination,
                    'distance': element_without_traffic['distance'],
                    'duration_without_traffic': duration_without_traffic,
                    'duration_with_traffic': duration_with_traffic,
                    'traffic_delay': {
                        'seconds': duration_with_traffic['value'] - duration_without_traffic['value'],
                        'text': self._format_time_difference(
                            duration_with_traffic['value'] - duration_without_traffic['value']
                        )
                    },
                    'departure_time': departure_time.strftime('%Y-%m-%d %H:%M:%S')
                }
            else:
                return {
                    'status': 'ERROR',
                    'error': 'Could not find route between addresses'
                }

        except googlemaps.exceptions.ApiError as e:
            return {
                'status': 'ERROR',
                'error': f'Google Maps API Error: {str(e)}'
            }
        except Exception as e:
            return {
                'status': 'ERROR',
                'error': f'Unexpected error: {str(e)}'
            }

    def _format_time_difference(self, seconds):
        """Format time difference in a human-readable way."""
        if seconds < 0:
            return "Traffic is actually faster (unusual)"
        elif seconds == 0:
            return "No traffic delay"
        elif seconds < 60:
            return f"{seconds} seconds delay"
        elif seconds < 3600:
            minutes = seconds // 60
            remaining_seconds = seconds % 60
            if remaining_seconds == 0:
                return f"{minutes} minutes delay"
            else:
                return f"{minutes} minutes {remaining_seconds} seconds delay"
        else:
            hours = seconds // 3600
            minutes = (seconds % 3600) // 60
            if minutes == 0:
                return f"{hours} hour{'s' if hours != 1 else ''} delay"
            else:
                return f"{hours} hour{'s' if hours != 1 else ''} {minutes} minutes delay"

    def print_results(self, result):
        """Print formatted results to console."""
        if result['status'] == 'OK':
            print("\n" + "="*60)
            print("TRAFFIC COMPARISON RESULTS")
            print("="*60)
            print(f"Origin: {result['origin']}")
            print(f"Destination: {result['destination']}")
            print(f"Distance: {result['distance']['text']}")
            print(f"Departure Time: {result['departure_time']}")
            print()
            print("TRAVEL TIMES:")
            print(f"  Without Traffic: {result['duration_without_traffic']['text']}")
            print(f"  With Traffic:    {result['duration_with_traffic']['text']}")
            print()
            print("TRAFFIC IMPACT:")
            if result['traffic_delay']['seconds'] > 0:
                print(f"  Extra Time Due to Traffic: {result['traffic_delay']['text']}")
                percentage_increase = (result['traffic_delay']['seconds'] /
                                     result['duration_without_traffic']['value']) * 100
                print(f"  Percentage Increase: {percentage_increase:.1f}%")
            else:
                print(f"  Traffic Impact: {result['traffic_delay']['text']}")
            print("="*60)
        else:
            print(f"\nError: {result['error']}")


def main():
    # Load environment variables
    load_dotenv()

    # Set up command line argument parsing
    parser = argparse.ArgumentParser(
        description="Compare travel times with and without traffic using Google Maps API"
    )
    parser.add_argument("origin", help="Starting address")
    parser.add_argument("destination", help="Destination address")
    parser.add_argument("--api-key", help="Google Maps API key (or set GOOGLE_MAPS_API_KEY env var)")
    parser.add_argument("--traffic-model", choices=['best_guess', 'pessimistic', 'optimistic'],
                       default='best_guess', help="Traffic model to use (default: best_guess)")

    args = parser.parse_args()

    # Get API key
    api_key = args.api_key or os.getenv('GOOGLE_MAPS_API_KEY')

    if not api_key:
        print("Error: Google Maps API key not provided.")
        print("Either:")
        print("1. Set GOOGLE_MAPS_API_KEY environment variable")
        print("2. Create a .env file with GOOGLE_MAPS_API_KEY=your_key")
        print("3. Use --api-key command line argument")
        print("\nGet your API key from: https://console.developers.google.com/")
        print("Make sure to enable the Distance Matrix API!")
        sys.exit(1)

    # Create traffic checker and get results
    checker = TrafficChecker(api_key)
    result = checker.get_travel_time(
        origin=args.origin,
        destination=args.destination,
        traffic_model=args.traffic_model
    )

    # Print results
    checker.print_results(result)

    # Return appropriate exit code
    sys.exit(0 if result['status'] == 'OK' else 1)


if __name__ == "__main__":
    main()
