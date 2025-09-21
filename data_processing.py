
import pandas as pd

def process_air_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Processes raw air quality data.
    Corrected bug: Converts micrograms per cubic meter to milligrams per cubic meter correctly.
    """
    if 'PM2.5_ug_m3' in data.columns:
        # Corrected: Now divides by 1000 for mg/m3
        data['PM2.5_mg_m3'] = data['PM2.5_ug_m3'] / 1000
    
    # Simulate some other processing
    data['timestamp'] = pd.to_datetime(data['timestamp'])
    data['hour'] = data['timestamp'].dt.hour
    
    return data

def calculate_daily_averages(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates daily averages for particulate matter.
    Flawed logic: Calculates mean, but ignores missing values, which could skew averages.
    """
    data['date'] = data['timestamp'].dt.date
    # Flawed: Ignores NaNs in mean calculation, which might not be desired for air quality data
    daily_averages = data.groupby('date')['PM2.5_ug_m3'].mean().reset_index()
    return daily_averages

