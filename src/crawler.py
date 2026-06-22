import os
import requests
import pandas as pd

def fetch_eur_usd_rates(api_key: str = "RDP5U37S72A53S6N", output_path: str = None) -> pd.DataFrame:
    """
    Fetches daily exchange rates from EUR to USD using Alpha Vantage API.
    
    Args:
        api_key (str): Alpha Vantage API Key. Defaults to a placeholder key.
        output_path (str): Optional path to save the resulting DataFrame as a CSV file.
        
    Returns:
        pd.DataFrame: DataFrame containing exchange rates with columns ['date', 'open', 'high', 'low', 'close']
    """
    url = f"https://www.alphavantage.co/query?function=FX_DAILY&from_symbol=EUR&to_symbol=USD&apikey={api_key}&datatype=json&outputsize=compact"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        json_data = response.json()
    except Exception as e:
        print(f"Error querying Alpha Vantage API: {e}")
        raise e
        
    data_series = json_data.get("Time Series FX (Daily)")
    if not data_series:
        error_msg = json_data.get("Note") or json_data.get("Error Message") or "Unknown response structure"
        raise ValueError(f"Could not retrieve time series data: {error_msg}")
        
    rows = []
    for date_str, values in data_series.items():
        row = [
            date_str,
            float(values.get("1. open")),
            float(values.get("2. high")),
            float(values.get("3. low")),
            float(values.get("4. close"))
        ]
        rows.append(row)
        
    df = pd.DataFrame(rows, columns=['date', 'open', 'high', 'low', 'close'])
    
    if output_path:
        # Ensure directories exist
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"Data saved successfully to {output_path}")
        
    return df

if __name__ == "__main__":
    # Test script execution
    try:
        print("Testing fetch_eur_usd_rates...")
        df = fetch_eur_usd_rates(output_path="data/raw/eur_usd_rates.csv")
        print(df.head())
    except Exception as err:
        print(f"Test run failed (expected if API limit reached or key invalid): {err}")
