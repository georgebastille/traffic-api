"""
Traffic API - Google Maps Travel Time Comparison Tool

A Python package that uses the Google Maps Distance Matrix API to compare
travel times between two addresses with and without traffic conditions.

Classes:
    TrafficChecker: Main class for getting travel time comparisons

Functions:
    main: Command-line interface entry point

Example:
    Basic usage:
        >>> from traffic_api import TrafficChecker
        >>> checker = TrafficChecker(api_key="your_api_key")
        >>> result = checker.get_travel_time("Origin", "Destination")
        >>> print(result)

    Command line usage:
        $ uv run traffic-checker "Origin Address" "Destination Address"
"""

from .traffic_checker import TrafficChecker, main

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

__all__ = ["TrafficChecker", "main"]
