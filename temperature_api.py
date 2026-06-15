# Implement the functions defined below to form a useful
# set of library functions.  Sometimes also called
# an Application Programming Interface or API

import csv


# The two functions below are given as useful examples to start with
def get_city_temperatures(filename, city_name):
    """
    Extract temperature data for a specific city from CSV file.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city to extract data for

    Returns:
    dict: Dictionary mapping 'YYYY-MM' to temperature (float)
          Returns empty dict if city not found
    """
    temperature_data = {}

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # Check if this row matches our city
            if row["City"] == city_name:
                # Extract year-month from date (format: 1849-01-01 -> 1849-01)
                date_str = row["dt"]
                year_month = date_str[:7]  # Take first 7 characters (YYYY-MM)

                # Get temperature, handle missing values
                temp_str = row["AverageTemperature"]
                if temp_str and temp_str.strip():  # Check if not empty
                    try:
                        temperature = float(temp_str)
                        temperature_data[year_month] = temperature
                    except ValueError:
                        # Skip rows with invalid temperature data
                        continue

    return temperature_data


def get_available_cities(filename, limit=None):
    """
    Get list of unique cities in the dataset.

    Parameters:
    filename (str): Path to the CSV file
    limit (int): Maximum number of cities to return (None for all)

    Returns:
    list: List of unique city names
    """
    cities = set()

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cities.add(row["City"])
            if limit and len(cities) >= limit:
                break

    return sorted(list(cities))


# =============================================================================
# ASSIGNMENT: Build a Temperature Data API
# =============================================================================
# Students should implement these 5 functions to create a complete API


def find_temperature_extremes(filename, city_name):
    """
    Find the hottest and coldest months on record for a city.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city

    Returns:
    dict: {
        'hottest': {'date': 'YYYY-MM', 'temperature': float},
        'coldest': {'date': 'YYYY-MM', 'temperature': float}
    }

    """
    # defining initial values of max_temp to smallest value and min_temp to largest value and max_date and min_date to None
    max_temp = float("-inf")
    min_temp = float("inf")
    max_date = min_date = None

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["City"] == city_name:

                temp_str = row["AverageTemperature"]
                date_str = row["dt"]  # date string
                year_month = date_str[:7]  # year_month string from the date string

                if temp_str and temp_str.strip():  # checks if non empty
                    try:
                        # checking for the maximum temperature and updating it in max_temp
                        if float(temp_str) > max_temp:
                            max_temp = float(temp_str)
                            # updating the year_month corresponding to the maximum temperature
                            max_date = year_month
                        # checking for the minimum temperature and updating it in min_temp
                        if float(temp_str) < min_temp:
                            min_temp = float(temp_str)
                            # updating the year_month corresponding to the minimum temperature
                            min_date = year_month
                    except ValueError:
                        # Skips rows with invalide temperature
                        continue

    Result = {
        "hottest": {"date": max_date, "temperature": max_temp},
        "coldest": {"date": min_date, "temperature": min_temp},
    }

    return Result


def get_seasonal_averages(filename, city_name, season):
    """
    Calculate average temperature for a specific season across all years.
    Never mind that Chennai only has Hot, Hotter and Hottest...

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    season (str): 'spring', 'summer', 'fall', or 'winter'

    Returns:
    dict: {
        'city': str,
        'season': str,
        'average_temperature': float
    }

    Assume: Spring = Mar,Apr,May; Summer = Jun,Jul,Aug;
          Fall = Sep,Oct,Nov; Winter = Dec,Jan,Feb

    """

    # Entered season first letter is capitalising
    season = season.capitalize()

    # Creating a dictionary associated with seasons and months
    dict_seasons = {
        "Spring": ["03", "04", "05"],
        "Summer": ["06", "07", "08"],
        "Fall": ["09", "10", "11"],
        "Winter": ["12", "01", "02"],
    }

    # Check for invalid seasons
    if season not in dict_seasons:
        print("Invalid Season")
        return None

    total_temperature = 0
    # Defining count to keep track of the number of temperatures
    count = 0

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if (
                row["City"] == city_name
            ):  # Checking if city name and seasons matches with the given

                date_str = row["dt"]
                month_str = date_str[
                    5:7
                ]  # Getting month string form date string( 1940-12-01 -> 12)

                if month_str in dict_seasons[season]:
                    temp_str = row["AverageTemperature"]

                    if temp_str and temp_str.strip():  # checks if non_empty
                        try:
                            # Adding the temperature to total temperature
                            total_temperature = total_temperature + float(temp_str)
                            # Incrementing the count
                            count = count + 1
                        except ValueError:
                            # Skips Invalide temperature row
                            continue
    try:
        avg_temperature = total_temperature / count
    except ZeroDivisionError:
        # Zero Division occur implies no valide temperature found(count=0)
        avg_temperature = None

    Result = {
        "city": city_name,
        "season": season,
        "average_temperature": avg_temperature,
    }

    return Result


def compare_decades(filename, city_name, decade1, decade2):
    """
    Compare average temperatures between two decades for a city.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    decade1 (int): First decade (e.g., 1980 for 1980s)
    decade2 (int): Second decade (e.g., 2000 for 2000s)

    Returns:
    dict: {
        'city': str,
        'decade1': {'period': '1980s', 'avg_temp': float, 'data_points': int},
        'decade2': {'period': '2000s', 'avg_temp': float, 'data_points': int},
        'difference': float,
        'trend': str  # 'warming', 'cooling', or 'stable'
    }

    """

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        total_temp1 = 0
        data_points1 = 0

        total_temp2 = 0
        data_points2 = 0

        for row in reader:

            if row["City"] == city_name:
                date_str = row["dt"]
                year_str = date_str[
                    :4
                ]  # Extracting year string form date string(1945-12-01 -> 1945)
                temp_str = row["AverageTemperature"]

                if temp_str and temp_str.strip():  # Checks if non empty

                    try:

                        if int(year_str) >= decade1 and int(year_str) < decade1 + 10:
                            # Adding temperature to total if condition satisfied
                            total_temp1 = total_temp1 + float(temp_str)
                            data_points1 = data_points1 + 1

                        elif int(year_str) >= decade2 and int(year_str) < decade2 + 10:
                            # Adding temperature and incrementing data point if condition satisfied
                            total_temp2 = total_temp2 + float(temp_str)
                            data_points2 = data_points2 + 1

                    except ValueError:
                        # Skips if Temperature is Invalide
                        continue

    try:
        avg_temp1 = total_temp1 / data_points1
    except ZeroDivisionError:
        # If data_points is zero then no Valide avg_temp
        avg_temp1 = None
    try:
        avg_temp2 = total_temp2 / data_points2
    except ZeroDivisionError:
        avg_temp2 = None

    # Calculating difference
    difference = avg_temp2 - avg_temp1

    # Calculating difference and trend
    if avg_temp1 != None and avg_temp2 != None:  # Check for valide avg_temp.
        # Calculating difference
        difference = avg_temp2 - avg_temp1

        # Checking for trend
        if difference > 0.001:
            trend = "warming"
        elif difference < -0.001:
            trend = "cooling"
        else:
            trend = "stable"  # when it is nearer to zero

    else:  # If one of avg_temp is None
        difference = None
        trend = "Invalid"

    Result = {
        "city": city_name,
        "decade1": {
            "period": str(decade1) + "s",
            "avg_temp": avg_temp1,
            "data_points": data_points1,
        },
        "decade2": {
            "period": str(decade2) + "s",
            "avg_temp": avg_temp2,
            "data_points": data_points2,
        },
        "difference": difference,
        "trend": trend,
    }

    return Result


def find_similar_cities(filename, target_city, tolerance=2.0):
    """
    Find cities with similar average temperatures to the target city.

    Parameters:
    filename (str): Path to the CSV file
    target_city (str): Reference city name
    tolerance (float): Temperature difference threshold in °C

    Returns:
    dict: {
        'target_city': str,
        'target_avg_temp': float,
        'similar_cities': [
            {'city': str, 'country': str, 'avg_temp': float, 'difference': float}
        ],
        'tolerance': float
    }

    """

    # Defining fucntion to find the average temperature of a city
    def avg_city_temp(data, cityname):
        temps = []  # To store temperatures of a city
        for row in data:
            if row["City"] == cityname and row["AverageTemperature"].strip():
                try:
                    temp = float(row["AverageTemperature"])
                    temps.append(temp)
                except ValueError:
                    continue
        if not temps:
            return None
        return sum(temps) / len(temps)

    # Defining cities with same average temperature as target_city with given tolearance
    similar_cities = []
    # Defining the different cities list to know the different cities
    different_cities = set()

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        data = list(reader)  # List of reader(rows)
        # Calculating target city average temperature
        target_avg_temp = avg_city_temp(data, target_city)

        if target_avg_temp != None:  # Check for average target temperature
            for row in data:
                if row["City"] not in different_cities:
                    # Calculating city average temperature
                    avg_temp_of_city = avg_city_temp(data, row["City"])

                    # If avg_temp_of_city is None add city to different cities and skip it
                    if avg_temp_of_city == None:
                        different_cities.add(row["City"])
                        continue

                    difference = avg_temp_of_city - target_avg_temp
                    # Finding absolute differnce and checking the condition
                    if abs(difference) <= tolerance:
                        # Appending to the similar_cities list if condition satisfies
                        similar_cities.append(
                            {
                                "city": row["City"],
                                "country": row["Country"],
                                "avg_temp": avg_temp_of_city,
                                "difference": difference,
                            }
                        )

                    different_cities.add(row["City"])

    Result = {
        "target_city": target_city,
        "target_avg_temp": target_avg_temp,
        "similar_cities": similar_cities,
        "tolerance": tolerance,
    }

    return Result


def get_temperature_trends(filename, city_name, window_size=5):
    """
    Calculate temperature trends using moving averages and identify patterns.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    window_size (int): Number of years for moving average calculation

    Returns:
    dict: {
        'city': str,
        'raw_annual_data': {'YYYY': float},  # Annual averages
        'moving_averages': {'YYYY': float},  # Moving averages
        'trend_analysis': {
            'overall_slope': float,  # °C per year
            'warming_periods': [{'start': year, 'end': year, 'rate': float}],
            'cooling_periods': [{'start': year, 'end': year, 'rate': float}]
        }
    }

    """

    monthly_data = get_city_temperatures(
        filename, city_name
    )  # Function defined at the top
    annual_data = compute_annual_averages(monthly_data)
    moving_avgs = compute_moving_average(annual_data, window_size)
    trend_analysis = analyze_trends(annual_data)

    return {
        "city": city_name,
        "raw_annual_data": annual_data,
        "moving_averages": moving_avgs,
        "trend_analysis": trend_analysis,
    }


# Defining Required funtions
def compute_annual_averages(monthly_data):
    """
    Convert monthly data to annual averages.

    Input: {'YYYY-MM': temp}
    Output: {'YYYY': avg_temp}
    """
    yearly = {}

    for ym, temp in monthly_data.items():
        year = ym[:4]
        if year not in yearly:
            yearly[year] = []
        yearly[year].append(temp)

    # average per year
    annual_avg = {}
    for year, temps in yearly.items():
        if temps:
            annual_avg[year] = sum(temps) / len(temps)

    return annual_avg  # no need to sort if CSV already ordered


def compute_moving_average(annual_data, window_size):
    """
    Compute moving averages for given window size.
    Input: {'YYYY': temp}
    Output: {'YYYY': moving_avg}
    """
    years = list(annual_data.keys())
    moving_avg_data = {}

    for i in range(len(years)):
        if i + 1 >= window_size:
            window_years = years[
                i + 1 - window_size : i + 1
            ]  # Years which have window_size temperatures before it
            values = [annual_data[y] for y in window_years]
            moving_avg_data[years[i]] = (
                sum(values) / window_size
            )  # calculating moving_average for window years

    return moving_avg_data


def compute_slope(x_vals, y_vals):
    """
    Compute the solpe Using formula
    slope = Σ((x-mean(x))*(y-mean(y))) / Σ((x-mean(x))^2)
    """
    n = len(x_vals)
    mean_x = sum(x_vals) / n
    mean_y = sum(y_vals) / n

    numerator = sum(
        (x_vals[i] - mean_x) * (y_vals[i] - mean_y) for i in range(n)
    )  # Numerater according to the formula
    denominator = sum(
        (x_vals[i] - mean_x) ** 2 for i in range(n)
    )  # denominator according to formula

    return numerator / denominator


def analyze_trends(annual_data):
    """
    Analyze warming and cooling periods using year-to-year trends.
    Returns: {
        'overall_slope': float,  # °C per year
        'warming_periods': [{'start': year, 'end': year, 'rate': float}],
        'cooling_periods': [{'start': year, 'end': year, 'rate': float}]
    }

    """

    years = [int(y) for y in annual_data.keys()]  # Converting string to int
    temps = [annual_data[str(y)] for y in years]

    # Overall slope
    overall_slope = compute_slope(years, temps)  # x_values=years, y_values=temps

    warming_periods = []
    cooling_periods = []

    start = years[0]
    prev_temp = temps[0]
    trend = None  # 'warming' or 'cooling'

    for i in range(1, len(years)):
        diff = temps[i] - prev_temp
        current_trend = "warming" if diff > 0 else "cooling" if diff < 0 else trend

        if trend is None:
            trend = current_trend

        if (
            current_trend != trend and trend is not None
        ):  # If trend changes stop and store and start new segment
            # variable(segment) to store each periods
            segment = {
                "start": start,
                "end": years[i - 1],
                "rate": (temps[i - 1] - annual_data[str(start)])
                / (
                    years[i - 1] - start + 1
                ),  # rate = total_temperature_differnce/no of years
            }
            if trend == "warming":
                warming_periods.append(segment)
            else:
                cooling_periods.append(segment)

            # starting new segment
            start = years[i - 1]
            trend = current_trend

        prev_temp = temps[i]

    # add final segment
    if trend is not None:
        segment = {
            "start": start,
            "end": years[-1],
            "rate": (temps[-1] - annual_data[str(start)]) / (years[-1] - start + 1),
        }
        if trend == "warming":
            warming_periods.append(segment)
        else:
            cooling_periods.append(segment)

    return {
        "overall_slope": overall_slope,
        "warming_periods": warming_periods,
        "cooling_periods": cooling_periods,
    }


# =============================================================================
# TESTING CODE
# =============================================================================


def test_api_functions():
    """
    Test all API functions with sample data.
    """
    filename = "GlobalLandTemperaturesByMajorCity.csv"
    test_city = "Madras"

    print("Testing Temperature Data API")
    print("=" * 40)

    # Test basic function
    temps = get_city_temperatures(filename, test_city)
    print(f"Basic function: Found {len(temps)} temperature records")

    # Test extremes
    extremes = find_temperature_extremes(filename, test_city)
    print(f"Extremes: Hottest = {extremes['hottest']['temperature']}°C")

    # Test seasonal averages
    summer_avg = get_seasonal_averages(filename, test_city, "summer")
    print(f"Seasonal: Summer average = {summer_avg['average_temperature']:.1f}°C")

    # Test decade comparison
    comparison = compare_decades(filename, test_city, 1980, 2000)
    print(f"Decades: Temperature change = {comparison['difference']:.2f}°C")

    # Test similar cities
    similar = find_similar_cities(filename, test_city, tolerance=3.0)
    print(f"Similar cities: Found {len(similar['similar_cities'])} matches")

    # Test trends
    trends = get_temperature_trends(filename, test_city)
    print(
        f"Trends: Overall slope = {trends['trend_analysis']['overall_slope']:.4f}°C/year"
    )


if __name__ == "__main__":
    test_api_functions()
