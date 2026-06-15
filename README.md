# Temperature Data Analysis API

## Overview

A Python-based API for analyzing historical temperature data from CSV datasets. The library provides functions to retrieve city temperatures, identify climate trends, compare decades, calculate seasonal averages, and find cities with similar temperature profiles.

## Features

- Extract temperature records for specific cities
- Find hottest and coldest recorded months
- Calculate seasonal average temperatures
- Compare temperature trends across decades
- Find cities with similar average temperatures
- Analyze long-term warming and cooling trends
- Compute moving averages and annual statistics

## Requirements

- Python 3.x
- CSV dataset containing temperature records

## Usage

Run the built-in test suite:

```bash
python temperature_api.py
```

## API Functions

| Function | Description |
|-----------|-------------|
| `get_city_temperatures()` | Retrieve monthly temperature data for a city |
| `get_available_cities()` | List cities available in the dataset |
| `find_temperature_extremes()` | Find hottest and coldest months |
| `get_seasonal_averages()` | Calculate seasonal temperature averages |
| `compare_decades()` | Compare average temperatures between decades |
| `find_similar_cities()` | Find cities with similar climates |
| `get_temperature_trends()` | Analyze long-term temperature trends |

## Example Output

- Hottest and coldest recorded months
- Seasonal temperature averages
- Decade-to-decade warming/cooling analysis
- Similar climate city recommendations
- Annual trends and moving averages

## Concepts Used

- CSV Data Processing
- Data Analysis
- Statistical Computations
- Moving Averages
- Trend Analysis
- Python Dictionaries and APIs

