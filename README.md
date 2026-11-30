# Meteorological and time-dependent influences on PM10 in Southeast England

Python analysis of hourly particulate matter (PM10, PM2.5) at two UK monitoring sites,
London Marylebone Road (roadside) and Rochester (Kent coast), from January 2018 to
February 2021, combined with hourly Heathrow weather data.

## Key findings
- Mean PM10 is about 34% higher at Marylebone Road than at Rochester (~21 vs ~16 µg/m³).
- PM10 peaks in spring and during morning and evening rush hours.
- PM10 falls with increasing rainfall and wind speed (~25 µg/m³ in calm conditions to ~16 µg/m³ in strong winds).

## What the code does
- Cleans the data by removing "Not verified" and "Suspect" readings and missing values
- Calculates overall, monthly, seasonal, hourly and day-of-week mean PM10 for each site
- Matches pollution data to temperature, rainfall, wind speed and wind direction
- Produces bar and line plots comparing the sites and the weather dependence

## Data
- Air quality: UK-AIR (DEFRA), hourly PM10 and PM2.5 for Marylebone Road and Rochester
- Weather: hourly Heathrow Airport observations [add source]

## Requirements
Python 3, pandas, numpy, matplotlib

## Usage
Place the three CSV files in the same folder as the script, then run:

    python pm10_analysis.py

## Limitations
Weather data comes from a single station (Heathrow), which is some distance from both
monitoring sites, and the analysis uses averaged data, which can hide short-term extremes.

Author: Thomas Izatt, University of Bristol
