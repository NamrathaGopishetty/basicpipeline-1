from kaggle.api.kaggle_api_extended import KaggleApi
from pathlib import Path
import time
k = KaggleApi()

def authenticate_credentials():
    try:
        k.authenticate()
        print("Authentication Successful")
        return True
    except Exception as e:
        print("Authentication failed!!")
        print(e)
        return False

def dataset_exists(dataset_name:str)->bool:
    try:
        k.dataset_list_files(dataset_name)
        print(f"{dataset_name} exists")
        return True
    except Exception as e:
        print(f"Dataset '{dataset_name}' does not exist or an error occurred.")
        print(f"Error details: {e}")
        return False

def create_dataset_file(folder_name:str):
    Path(folder_name).mkdir(parents=True, exist_ok=True)
    



def get_dataset(data_set:str, loc: str):
    data_loc = data_set.split('/')[1]
    loc_path = Path(loc) / data_loc  
    
    if loc_path.exists() and any(loc_path.iterdir()):
        print(f"Dataset already exists at: {loc_path.resolve()}")
        return

    create_dataset_file(loc_path)
    
    if authenticate_credentials() and dataset_exists(data_set):
        start = time.time()
        k.dataset_download_files(data_set, path=loc_path, unzip=True)
        end = time.time()
        print(f"Downloaded Files in: {end - start:.4f} seconds")


get_dataset("jayjoshi37/smartphone-usage-and-addiction-prediction","./data")
