
import pandas as pd

def process_air_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Processes raw air quality data.
    Simulated bug: Incorrectly converts micrograms per cubic meter to milligrams per cubic meter
    by dividing by 100 instead of 1000.
    """
    if 'PM2.5_ug_m3' in data.columns:
        # Bug: Should be / 1000 for mg/m3
        data['PM2.5_mg_m3'] = data['PM2.5_ug_m3'] / 100
    
    # Simulate some other processing
    data['timestamp'] = pd.to_datetime(data['timestamp'])
    data['hour'] = data['timestamp'].dt.hour
    
    return data

def calculate_daily_averages(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates daily averages for particulate matter.
    This function will be intentionally flawed for the PR.
    """
    # Flawed logic: simply takes the first reading of the day as the average
    data['date'] = data['timestamp'].dt.date
    daily_averages = data.groupby('date').first().reset_index()
    return daily_averages[['date', 'PM2.5_ug_m3']]

