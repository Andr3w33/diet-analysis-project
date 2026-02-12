from azure.storage.blob import BlobServiceClient
import pandas as pd
import io
import json
import os
from datetime import datetime

def process_nutritional_data_from_azurite():
    # 1. Standard Azurite Credentials
    account_name = "devstoreaccount1"
    account_key = "Eby8vdM02xNOcqFeqCnrC4xF6iC9PfmQNGBGzLvlCnWLjxyupmG2yr7L9RRreW6X95UQ6kw=="
    blob_service_url = "http://127.0.0.1:10000/devstoreaccount1"

    try:
        # 2. Initialize client with a specific API version for compatibility
        # This prevents the 'AuthorizationFailure' caused by too-new headers
        blob_service_client = BlobServiceClient(
            account_url=blob_service_url, 
            api_version="2019-12-12" 
        )

        container_name = 'datasets'
        blob_name = 'All_Diets.csv'

        # 3. Connect and Download
        blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
        
        print(f"Connecting to Azurite at {blob_service_url}...")
        stream = blob_client.download_blob().readall()
        
        # 4. Process Data
        df = pd.read_csv(io.BytesIO(stream))
        avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()

        # 5. Save to Simulated NoSQL (JSON)
        if not os.path.exists('simulated_nosql'):
            os.makedirs('simulated_nosql')
            
        result_path = 'simulated_nosql/results.json'
        result = avg_macros.reset_index().to_dict(orient='records')
        with open(result_path, 'w') as f:
            json.dump(result, f, indent=4)

        return f"SUCCESS: Processed {len(df)} rows at {datetime.now()}"

    except Exception as e:
        return f"CONNECTION ERROR: {str(e)}"

if __name__ == "__main__":
    print(process_nutritional_data_from_azurite())