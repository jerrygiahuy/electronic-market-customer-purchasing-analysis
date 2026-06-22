import os
import pandas as pd

def clean_loyalty_member(input_path: str, output_path: str) -> pd.DataFrame:
    """
    Cleans the electronic sales dataset by converting 'Loyalty Member' values ('Yes'/'No') to 1/0.
    
    Args:
        input_path (str): Path to raw Electronic Sales CSV.
        output_path (str): Path to write cleaned CSV.
        
    Returns:
        pd.DataFrame: Cleaned DataFrame.
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
        
    df = pd.read_csv(input_path)
    
    # Map Loyalty Member: Yes -> 1, No -> 0
    if 'Loyalty Member' in df.columns:
        df['Loyalty Member'] = df['Loyalty Member'].map({'Yes': 1, 'No': 0})
    else:
        print("Warning: 'Loyalty Member' column not found in dataset columns.")
        
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned loyalty member dataset saved to: {output_path}")
    
    return df


def filter_and_clean_movies(input_path: str, output_path: str) -> pd.DataFrame:
    """
    Filters movie dataset for English movies released since 2000, 
    and drops text-heavy overview and original title columns.
    
    Args:
        input_path (str): Path to raw Movies CSV.
        output_path (str): Path to write cleaned CSV.
        
    Returns:
        pd.DataFrame: Cleaned DataFrame.
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
        
    df_raw = pd.read_csv(input_path)
    
    # Format release date
    df_raw['release_date'] = pd.to_datetime(df_raw['release_date'], errors='coerce')
    
    # Apply filters: year >= 2000, status is 'Released', original language is 'en'
    df_clean = df_raw.loc[
        (df_raw['release_date'].dt.year >= 2000) & 
        (df_raw['status'] == 'Released') & 
        (df_raw['original_language'] == 'en')
    ].copy()
    
    # Drop unneeded columns
    cols_to_drop = [col for col in ['overview', 'original_title'] if col in df_clean.columns]
    df_clean = df_clean.drop(columns=cols_to_drop)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    df_clean.to_csv(output_path, index=False)
    print(f"Cleaned movies dataset saved to: {output_path}")
    
    return df_clean


def explode_movie_genres(df_or_path, output_path: str) -> pd.DataFrame:
    """
    Parses and explodes the comma-separated genres column of a movies dataset.
    
    Args:
        df_or_path (pd.DataFrame or str): DataFrame or path to Movies CSV.
        output_path (str): Path to write exploded genres CSV.
        
    Returns:
        pd.DataFrame: Exploded genres DataFrame.
    """
    if isinstance(df_or_path, str):
        if not os.path.exists(df_or_path):
            raise FileNotFoundError(f"File not found: {df_or_path}")
        df = pd.read_csv(df_or_path)
    else:
        df = df_or_path.copy()
        
    if 'movie_id' not in df.columns or 'genres' not in df.columns:
        raise ValueError("DataFrame must contain 'movie_id' and 'genres' columns.")
        
    df_genres = df[['movie_id', 'genres']].copy()
    
    # Split comma-separated string genres into a list and explode
    df_genres['genres'] = df_genres['genres'].astype(str).str.split(', ')
    df_genres = df_genres.explode('genres')
    df_genres = df_genres.rename(columns={'genres': 'genre'})
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    df_genres.to_csv(output_path, index=False)
    print(f"Exploded genres dataset saved to: {output_path}")
    
    return df_genres
