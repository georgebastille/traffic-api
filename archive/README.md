# Traffic API - Travel Time Comparison Tool

A Python package that uses the Google Maps Distance Matrix API to compare travel times between two addresses with and without traffic conditions. Built with modern Python tooling using `uv` for fast dependency management.

## Features

- Compare travel times with and without traffic
- Calculate traffic delay in minutes/hours
- Show percentage increase due to traffic
- Support for different traffic models (best_guess, pessimistic, optimistic)
- Clean, formatted output
- Command-line interface
- Environment variable support for API key security

## Prerequisites

1. **Google Maps API Key**: You'll need a Google Maps API key with the Distance Matrix API enabled
   - Go to [Google Cloud Console](https://console.developers.google.com/)
   - Create a new project or select an existing one
   - Enable the "Distance Matrix API"
   - Create credentials (API key)
   - Optionally restrict the API key to specific APIs and IP addresses for security

2. **Python 3.9+**: Make sure you have Python 3.9 or higher installed

3. **uv**: Install uv for fast Python package management
   ```bash
   # On macOS and Linux:
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # On Windows:
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   
   # Or with pip:
   pip install uv
   ```

## Installation

1. Clone or download this repository:
```bash
git clone <repository-url>
cd traffic-api
```

2. Install the project and its dependencies using uv:
```bash
# Install dependencies
uv sync

# Or install in development mode with optional dev dependencies
uv sync --extra dev
```

3. Set up your API key (choose one method):

   **Option A: Environment Variable**
   ```bash
   export GOOGLE_MAPS_API_KEY="your_api_key_here"
   ```

   **Option B: .env File (Recommended)**
   ```bash
   cp .env.example .env
   # Edit .env and add your API key
   ```

   **Option C: Command Line Argument**
   ```bash
   # Use --api-key flag when running the script
   ```

## Usage

### Basic Usage

```bash
# Using uv run (recommended)
uv run traffic_checker.py "1600 Amphitheatre Parkway, Mountain View, CA" "1 Hacker Way, Menlo Park, CA"

# Or activate the virtual environment and run directly
uv sync
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python traffic_checker.py "1600 Amphitheatre Parkway, Mountain View, CA" "1 Hacker Way, Menlo Park, CA"

# Or using the installed console script
uv run traffic-checker "1600 Amphitheatre Parkway, Mountain View, CA" "1 Hacker Way, Menlo Park, CA"
```

### Advanced Usage

```bash
# Use pessimistic traffic model
uv run traffic_checker.py "Origin Address" "Destination Address" --traffic-model pessimistic

# Provide API key via command line
uv run traffic_checker.py "Origin Address" "Destination Address" --api-key your_api_key_here

# Run the example script
uv run example.py
```

### Command Line Options

- `origin`: Starting address (required)
- `destination`: Destination address (required)
- `--api-key`: Google Maps API key (optional if set via environment)
- `--traffic-model`: Traffic model to use (default: best_guess)
  - `best_guess`: Uses historical traffic data and current conditions
  - `pessimistic`: Uses historical traffic data for worst-case scenario
  - `optimistic`: Uses historical traffic data for best-case scenario

## Example Output

```
============================================================
TRAFFIC COMPARISON RESULTS
============================================================
Origin: 1600 Amphitheatre Parkway, Mountain View, CA, USA
Destination: 1 Hacker Way, Menlo Park, CA, USA
Distance: 11.2 mi
Departure Time: 2024-01-15 14:30:00

TRAVEL TIMES:
  Without Traffic: 19 mins
  With Traffic:    32 mins

TRAFFIC IMPACT:
  Extra Time Due to Traffic: 13 minutes delay
  Percentage Increase: 68.4%
============================================================
```

## Code Structure

```
traffic-api/
├── __init__.py              # Package initialization
├── traffic_checker.py       # Main TrafficChecker class and CLI
├── example.py              # Advanced usage examples
├── demo.py                 # Interactive demonstration script
├── pyproject.toml          # Project configuration and dependencies (uv)
├── uv.lock                 # Dependency lock file for reproducible builds
├── .env.example            # Template for environment variables
├── .gitignore              # Git ignore rules
└── README.md               # This documentation
```

### Key Files:
- **`traffic_checker.py`**: Core implementation with `TrafficChecker` class
- **`demo.py`**: Run `uv run demo.py` to see examples without an API key
- **`example.py`**: Programmatic usage examples and batch processing
- **`pyproject.toml`**: Modern Python project configuration with uv support

## Development

If you want to contribute or modify the code:

```bash
# Install with development dependencies
uv sync --extra dev

# Run code formatting
uv run black .

# Run linting
uv run flake8

# Run type checking
uv run mypy traffic_checker.py

# Add new dependencies
uv add package-name

# Add development dependencies
uv add --dev package-name
```

## API Costs

The Google Maps Distance Matrix API has usage-based pricing:
- First 200 requests per day are free
- After that, costs vary by region (typically $5-10 per 1000 requests)
- Check current pricing at [Google Maps Platform Pricing](https://developers.google.com/maps/billing-and-pricing/pricing)

## Error Handling

The script handles various error conditions:
- Invalid API key
- Network connectivity issues
- Invalid addresses
- API quota exceeded
- Route not found

## Security Notes

- Never commit your API key to version control
- Use environment variables or .env files for API keys
- Consider restricting your API key to specific IPs/domains in production
- Monitor your API usage to avoid unexpected charges

## Quick Start

1. **Get your API key** from [Google Cloud Console](https://console.developers.google.com/)
2. **Install uv**: `curl -LsSf https://astral.sh/uv/install.sh | sh`
3. **Clone and setup**:
   ```bash
   git clone <repository-url>
   cd traffic-api
   uv sync
   echo "GOOGLE_MAPS_API_KEY=your_key_here" > .env
   ```
4. **Run**:
   ```bash
   uv run traffic-checker "San Francisco, CA" "Los Angeles, CA"
   ```

## Package Features

✅ **Modern Python tooling** with `uv` for fast dependency management  
✅ **Command-line interface** with helpful options  
✅ **Programmatic API** for integration into other projects  
✅ **Multiple traffic models** (best_guess, pessimistic, optimistic)  
✅ **Comprehensive error handling** with detailed messages  
✅ **Environment variable support** for secure API key management  
✅ **Batch processing** capabilities for multiple routes  
✅ **Future departure time** support for planning  
✅ **Clean, formatted output** with traffic delay calculations  

## Troubleshooting

1. **"API key not provided" error**: Make sure your API key is set correctly
2. **"Could not find route" error**: Check that both addresses are valid
3. **API errors**: Verify your API key has the Distance Matrix API enabled
4. **Quota exceeded**: Check your API usage in Google Cloud Console
5. **uv not found**: Install uv following the instructions in the Installation section

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For development:

```bash
# Install with development dependencies
uv sync --extra dev

# Run formatting
uv run black .

# Run linting  
uv run flake8

# Run type checking
uv run mypy traffic_checker.py
```

## License

This project is open source. Feel free to modify and distribute as needed.

---

**Built with ❤️ using `uv` for modern Python package management**