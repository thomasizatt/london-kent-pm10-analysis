filename_Roc = "Rochester_AirQualityDataHourly_2018-2021_clean.csv"
filename_Mar = "Marylebone_AirQualityDataHourly_2018-2021_clean.csv"
filename_Weather = "Weather_data_hourly_Heathrow-Airport.csv"
import os
import matplotlib.pyplot as plt

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pathlib

df_Roc = pd.read_csv(pathlib.Path(__file__).resolve().parent / filename_Roc, skiprows = 4, index_col = "Date Time")
df_Mar = pd.read_csv(pathlib.Path(__file__).resolve().parent / filename_Mar, skiprows = 4, index_col = "Date Time")
#Loads csv files into panda dataframes, skips the first 4 rows as they are preamble 
#sets the "Date time" column as the index

df_Mar.index = pd.to_datetime(df_Mar.index)
df_Roc.index = pd.to_datetime(df_Roc.index)
#Converts the index to date time format where day is first, makes it easier when sorting/operating with times





Mar_mean_PM10_overall = (df_Mar["PM10 particulate matter (Hourly measured)"]
                         .replace(r"^[NS].*", np.nan, regex=True)
                         .astype(float)
                         .mean()
                         )
Roc_mean_PM10_overall = (df_Roc["PM10 particulate matter (Hourly measured)"]
                         .replace(r"^[NS].*", np.nan, regex=True)
                         .astype(float)
                         .mean()
                         )
#These calculate the overall mean PM10 over the full time range for each site

#Explanation for data cleaning:
#The code selects the PM10 column, looks at the raw data (r) then the start of the string (^) 
#It then excludes anything beginning with N or S, this includes "No Data" "N" data or "S"data
#"N" data and "S" data are not verified data and suspect data repectably so should be removed
#(.*)  means anything after that aswell
#regex=True tells pandas to interpret the pattern as a regular expression
#Rather than matching the exact string literally
#Then it works its way down the column


#Converts the values to floats then calculates the mean


Mar_mean_PM10_monthly = (df_Mar["PM10 particulate matter (Hourly measured)"]
                         .replace(r"^[NS].*", np.nan, regex=True)
                         .astype(float)
                         .groupby(df_Mar.index.month)
                         .mean()
                         )
Roc_mean_PM10_monthly = (df_Roc["PM10 particulate matter (Hourly measured)"]
                        .replace(r"^[NS].*", np.nan, regex=True)
                        .astype(float)
                        .groupby(df_Roc.index.month)
                        .mean()
                        )
#These calculate the mean PM10 for each month for each site
#See Explanation for data cleaning
#The data is grouped by the month number from the Date Time index
#The mean PM10 value is calculated for each month

print("Overall average difference in PM10 between Marylebourne and Rochester is ",
      round(abs(Mar_mean_PM10_overall - Roc_mean_PM10_overall),3),"μg/m³")
#Calculates the difference in overall PM10 between Marylebone and Rochester
#abs() is used so the result is positive and round() makes the output easier to read

# Calculate monthly difference
diff_by_month = Mar_mean_PM10_monthly - Roc_mean_PM10_monthly
positive_diff_by_month = abs(diff_by_month)

# Month names mapping
month_names = {
    1:"Jan", 2:"Feb", 3:"Mar", 4:"Apr", 5:"May", 6:"Jun",
    7:"Jul", 8:"Aug", 9:"Sep", 10:"Oct", 11:"Nov", 12:"Dec"
}

# Rename index BEFORE plotting (this fixes the issue)
positive_diff_by_month.index = [month_names[m] for m in positive_diff_by_month.index]
diff_by_month.index = positive_diff_by_month.index  # keep colours aligned

# Set colours (based on original sign of difference)
month_colours = ["red" if val < 0 else "steelblue" for val in diff_by_month]

# Plot
ax = positive_diff_by_month.plot(kind="bar", color=month_colours)

ax.set_ylabel("PM10 difference (μg/m³)")
ax.set_xlabel("Month of the year")
ax.set_title("Average PM10 Difference by Month")

plt.tight_layout()
plt.show()

#Creates a bar chart showing the monthly difference in PM10 between Rochester and Marylebone


fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(Mar_mean_PM10_monthly.index, Mar_mean_PM10_monthly.values, label="Marylebone", marker="o")
ax.plot(Roc_mean_PM10_monthly.index, Roc_mean_PM10_monthly.values, label="Rochester", marker="o")

ax.set_xlabel("Month")
ax.set_ylabel("PM10 (μg/m³)")
ax.set_title("Average PM10 by Month")
ax.legend()

#Creates a line graph comparing monthly average PM10 in Marylebone and Rochester
#The legend identifies each location and dots are used as markers for each data point
#Maps month numbers to month names for use in labelling the x-axis

ax.set_xticks(Mar_mean_PM10_monthly.index)
ax.set_xticklabels([month_names[m] for m in Mar_mean_PM10_monthly.index])

#Sets the x-axis incriments to the month numbers and labels them with month names 

plt.tight_layout()
plt.show()

#Assigns each month to a season
#Winter = (Dec, Jan, Feb) Spring = (Mar, Apr, May) Summer = (Jun, Jul, Aug) Autumn = (Sep, Oct, Nov)

season_names = {12: "Winter", 1: "Winter", 2: "Winter",3: "Spring", 4: "Spring", 5: "Spring",6:
                "Summer", 7: "Summer", 8: "Summer",9: "Autumn", 10: "Autumn", 11: "Autumn"}

#Maps each data point to its corresponding season using the month from the index

Mar_season = df_Mar.index.month.map(season_names)
Roc_season = df_Roc.index.month.map(season_names)


#These calculate the mean PM10 for each season for each site
#See Explanation for data cleaning
#The data is grouped by season rather than month
#The mean PM10 value is calculated for each season

Mar_mean_PM10_seasonal = (
    df_Mar["PM10 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True)
    .astype(float)
    .groupby(Mar_season)
    .mean()
)

Roc_mean_PM10_seasonal = (
    df_Roc["PM10 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True)
    .astype(float)
    .groupby(Roc_season)
    .mean()
)


#Reorders the seasons into the correct chronological order

season_order = ["Winter", "Spring", "Summer", "Autumn"]

Mar_mean_PM10_seasonal = Mar_mean_PM10_seasonal.reindex(season_order)
Roc_mean_PM10_seasonal = Roc_mean_PM10_seasonal.reindex(season_order)


#Combines the seasonal data into one table so both sites can be plotted together

seasonal_PM10 = pd.DataFrame({"Marylebone": Mar_mean_PM10_seasonal,"Rochester": Roc_mean_PM10_seasonal})


#Creates a bar chart comparing seasonal average PM10 in Marylebone and Rochester

seasonal_PM10.plot(kind="bar", figsize=(8, 5))

plt.xlabel("Season")
plt.ylabel("PM10 (μg/m³)")
plt.title("Average PM10 by Season")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()



Mar_mean_PM10_hourly = (df_Mar["PM10 particulate matter (Hourly measured)"]
                        .replace(r"^[NS].*", np.nan, regex=True)
                        .astype(float)
                        .groupby(df_Mar.index.hour)
                        .mean())

Roc_mean_PM10_hourly = (df_Roc["PM10 particulate matter (Hourly measured)"]
                       .replace(r"^[NS].*", np.nan, regex=True)
                       .astype(float)
                       .groupby(df_Roc.index.hour)
                       .mean())

#These calculate the mean PM10 for each hour in the day for each site
#See Explanation for data cleaning
#The data is grouped by the hour number from the Date Time index
#The mean PM10 value is calculated for each hour


fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(Mar_mean_PM10_hourly.index, Mar_mean_PM10_hourly.values, label="Marylebone", marker="o")
ax.plot(Roc_mean_PM10_hourly.index, Roc_mean_PM10_hourly.values, label="Rochester", marker="o")

#Creates a line graph comparing hourly average PM10 in Marylebone and Rochester
#The legend identifies each location and dots are used as markers for each data point

ax.axvspan(0, 6, alpha=0.1, color="Blue", label="Night")
ax.axvspan(6, 9, alpha=0.1, color="Yellow", label="Morning rushhour")
ax.axvspan(9, 17, alpha=0.1, color="Green", label="Daytime")
ax.axvspan(17, 20, alpha=0.1, color="Red", label="Evening rushhour")
ax.axvspan(20, 24, alpha=0.1, color="Blue")

#Adds background to show different parts of the day

ax.set_xlabel("Hour of day")
ax.set_ylabel("PM10 (μg/m³)")
ax.set_title("Average PM10 Hourly")
ax.set_xticks(range(0, 24))
ax.legend()

#Labels the axes, adds a title, sets x-axis ticks from 0 to 23, and adds a legend

plt.tight_layout()
plt.show()


hourly_diff = Mar_mean_PM10_hourly - Roc_mean_PM10_hourly
positive_hourly_diff = abs(hourly_diff)

#Calculates the hourly PM10 difference between Marylebone and Rochester
#abs() so that the value is always positive in positive_hourly_diff
#Postive_hourly_diff used so that hourly_diff can be used in the calculation below

hourly_colours = ["red" if val < 0 else "steelblue" for val in hourly_diff]

#If Rochester's PM10 was greater than Marylebone's, then the bar would be displayed as red    
#Steelblue used as blue is too blinding

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(positive_hourly_diff.index, positive_hourly_diff.values, color=hourly_colours)
ax.set_xlabel("Hour of day")
ax.set_ylabel("PM10 difference (μg/m³)")
ax.set_title("Hourly PM10 Difference")
ax.set_xticks(range(0, 24))
#Creates a bar chart showing the hourly PM10 difference between Marylebone and Rochester
plt.tight_layout()
plt.show()

#Assigns each day number to a day name
#0 = Monday through to 6 = Sunday
day_names = {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu",4: "Fri", 5: "Sat", 6: "Sun"}

#Maps each data point to its corresponding day using the index

Mar_day = df_Mar.index.dayofweek.map(day_names)
Roc_day = df_Roc.index.dayofweek.map(day_names)

#These calculate the mean PM10 for each day of the week for each site
#See Explanation for data cleaning
#The data is grouped by day of the week rather than time
#The mean PM10 value is calculated for each day

Mar_mean_PM10_daily = (
    df_Mar["PM10 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True)
    .astype(float)
    .groupby(Mar_day)
    .mean()
    )

Roc_mean_PM10_daily = (
    df_Roc["PM10 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True)
    .astype(float)
    .groupby(Roc_day)
    .mean()
    )
#Reorders the days into the correct chronological order

day_order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

Mar_mean_PM10_daily = Mar_mean_PM10_daily.reindex(day_order)
Roc_mean_PM10_daily = Roc_mean_PM10_daily.reindex(day_order)
#Combines the daily data into one table so both sites can be plotted together

daily_PM10 = pd.DataFrame({"Marylebone": Mar_mean_PM10_daily,"Rochester": Roc_mean_PM10_daily})
#Creates a bar chart comparing daily average PM10 in Marylebone and Rochester

daily_PM10.plot(kind="bar", figsize=(8, 5))

plt.xlabel("Day of the Week")
plt.ylabel("PM10 (μg/m³)")
plt.title("Average PM10 by Day of the Week")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()




df_weather = pd.read_csv(pathlib.Path(__file__).resolve().parent / "Weather_data_hourly_Heathrow-Airport.csv",index_col="Date_Hour")
df_weather.index = pd.to_datetime(df_weather.index)
df_weather = df_weather.loc["2018-01-01":"2021-02-28"]
#Loads weather data, sets the Date_Hour column as a datetime index and aligns the time period with that of our previous datasets

pm10 = pd.to_numeric(df_Mar["PM10 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True),
    errors="coerce")

pm25 = pd.to_numeric(df_Mar["PM2.5 particulate matter (Hourly measured)"]
    .replace(r"^[NS].*", np.nan, regex=True),
     errors="coerce")
#errors="coerce" converts any non-numeric values into NaN so they are ignored in calculations



df_combined = pd.DataFrame({
    "PM10": pm10,
    "PM2.5": pm25,
    "Temp": df_weather["Temperature (degrees C)"],
    "Rain": df_weather["Precipitation (mm)"],
    "WindSpeed": df_weather["Wind speed (km/h)"]
}).dropna()
#Creates one combined DataFrame containing PM10, PM2.5, Temperature, Rainfall and Windspeed
#.dropna() removes rows with missing values so only complete matching data is used


df_combined["RainCategory"] = pd.cut(
    df_combined["Rain"],
    bins=[-0.1, 0, 1, 4, 32, np.inf],
    labels=["No rain", "Light rain", "Moderate rain", "Heavy rain", "Very Heavy rain"])

#Categorises rainfall values into defined ranges
#Bins split rainfall into intensity levels (in mm)
#Labels assign readable category names to each range
#-0.1 ensures that 0 rainfall is included in "No rain"


rain_counts = df_combined["RainCategory"].value_counts()

#Counts how many data points fall into each rainfall category


rain_valid_categories = rain_counts[rain_counts >= 30].index

#Filters out categories with fewer than 30 data points
#Ensures results are statistically more reliable by removing small sample sizes


df_filtered = df_combined[df_combined["RainCategory"].isin(rain_valid_categories)]

#Keeps only rows where the rainfall category is considered valid
#Removes less reliable categories from further analysis


rain_pm = df_filtered.groupby("RainCategory")[["PM10", "PM2.5"]].mean()

#Groups the data by rainfall category
#Calculates the mean PM10 and PM2.5 values for each category


rain_pm.plot(kind="bar")

#Creates a bar chart comparing PM10 and PM2.5 across rainfall categories


plt.ylabel("Particulate matter concentration (μg/m³)")
plt.title("Average PM10 and PM2.5 vs Rainfall Category")
plt.xticks(rotation=0)
plt.legend(["PM10", "PM2.5"])

#Labels axes and title
#Keeps x-axis labels horizontal for readability
#Adds legend to distinguish between PM10 and PM2.5


plt.tight_layout()
plt.show()


print(rain_counts)

#Outputs the number of data points in each rainfall category
#Useful for checking how much data supports each category


#Add wind direction to combined dataset
df_combined["WindDir"] = df_weather["Wind direction (degrees)"]

#Groups wind direction into categories (cardinal and intercardinal directions)
df_combined["WindDirCategory"] = pd.cut(
    df_combined["WindDir"],
    bins=[0, 45, 90, 135, 180, 225, 270, 315, 360],
    labels=["North","North East", "East", "South East", "South", "South West", "West", "North West"]
)

#Counts how many data points fall into each wind direction category
wind_dr_counts = df_combined["WindDirCategory"].value_counts()

#Filters out categories with fewer than 30 data points
#Ensures results are more reliable by removing small sample sizes
wind_dr_valid_categories = wind_dr_counts[wind_dr_counts >= 30].index

#Keeps only rows with valid wind direction categories
df_filtered = df_combined[df_combined["WindDirCategory"].isin(wind_dr_valid_categories)]

#Calculates the mean PM10 and PM2.5 for each wind direction
wind_dir_pm = df_filtered.groupby("WindDirCategory")[["PM10", "PM2.5"]].mean()

#Creates a bar chart comparing PM10 and PM2.5 across wind directions
wind_dir_pm.plot(kind="bar")

plt.ylabel("Particulate matter concentration (μg/m³)")
plt.title("Average PM10 and PM2.5 vs Wind Direction")
plt.xticks(rotation=0)
plt.legend(["PM10", "PM2.5"])

#Labels axes and title
#Keeps x-axis labels horizontal for readability
#Adds legend to distinguish between PM10 and PM2.5

plt.tight_layout()
plt.show()

#Outputs the number of data points in each wind direction category
print(wind_dr_counts)



#Categorises temperature values into defined ranges (in °C)
df_combined["Temperature range (°C)"] = pd.cut(
    df_combined["Temp"], 
    bins=[-10, 0, 10, 20, 30, np.inf],
    labels=["-10 - 0", "0 - 10", "10 - 20", "20 - 30"," >30"])

#Counts how many data points fall into each temperature range
temp_counts = df_combined["Temperature range (°C)"].value_counts()

#Filters out categories with fewer than 30 data points
#Ensures results are more reliable by removing small sample sizes
temp_valid_categories = temp_counts[temp_counts >= 30].index

#Keeps only rows with valid temperature categories
df_filtered = df_combined[df_combined["Temperature range (°C)"].isin(temp_valid_categories)]


#Groups data by temperature range
#Calculates mean PM10 and PM2.5 for each category
temp_pm = df_filtered.groupby("Temperature range (°C)")[["PM10", "PM2.5"]].mean()

#Creates a bar chart comparing PM10 and PM2.5 across temperature ranges
temp_pm.plot(kind="bar")

plt.ylabel("Particulate matter concentration (μg/m³)")
plt.title("Average PM10 and PM2.5 vs Temperature")
plt.xticks(rotation=0)
plt.legend(["PM10", "PM2.5"])

#Labels axes and title
#Keeps x-axis labels horizontal for readability
#Adds legend to distinguish between PM10 and PM2.5

plt.tight_layout()
plt.show()


#Outputs the number of data points in each temperature range
print(temp_counts)


#Categorises wind speed into Beaufort scale ranges
df_combined["BeaufortCategory"] = pd.cut(
    df_combined["WindSpeed"],
    bins=[0, 2, 5, 11, 19, 29, 39, 50, 61, 74, 87, 101, 116, np.inf],
    labels=["Calm","Light air","Light breeze","Gentle breeze","Moderate breeze","Fresh breeze",
            "Strong breeze","Moderate gale","Fresh gale","Strong gale","Whole gale","Violent gale","Hurricane"])

#Counts how many data points fall into each Beaufort category
windspeed_counts = df_combined["BeaufortCategory"].value_counts()

#Filters out categories with fewer than 30 data points
#Ensures results are more reliable by removing small sample sizes
windspeed_valid_categories = windspeed_counts[windspeed_counts >= 30].index

#Keeps only rows with valid wind speed categories
df_filtered = df_combined[df_combined["BeaufortCategory"].isin(windspeed_valid_categories)]


#Groups data by Beaufort category
#Calculates mean PM10 and PM2.5 for each category
wind_pm = df_filtered.groupby("BeaufortCategory")[["PM10", "PM2.5"]].mean()

#Creates a bar chart comparing PM10 and PM2.5 across wind speed categories
wind_pm.plot(kind="bar", figsize=(10, 5))

plt.xlabel("Wind (Beaufort scale)")
plt.ylabel("Particulate matter concentration (μg/m³)")
plt.title("Average PM10 and PM2.5 vs Wind Speed")
plt.xticks(rotation=45)
plt.legend(["PM10", "PM2.5"])

#Labels axes and title
#Rotates x-axis labels slightly for readability due to longer category names
#Adds legend to distinguish between PM10 and PM2.5

plt.tight_layout()
plt.show()

#Outputs the number of data points in each Beaufort category
print(windspeed_counts)

