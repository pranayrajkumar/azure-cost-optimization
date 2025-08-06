import os
import json
from azure.cosmos import CosmosClient
from azure.storage.blob import BlobServiceClient

def main(req):
    record_id = req.params.get('id')
    cosmos = CosmosClient.from_connection_string(os.environ['COSMOS_DB_CONNECTION'])
    container = cosmos.get_database_client('billingdb').get_container_client('records')

    try:
        item = container.read_item(item=record_id, partition_key='billing')
        return item
    except:
        blob_service = BlobServiceClient.from_connection_string(os.environ['BLOB_CONNECTION_STRING'])
        archive_container = blob_service.get_container_client('billing-archive')
        blob_client = archive_container.get_blob_client(f"{record_id}.json")
        data = blob_client.download_blob().readall()
        return json.loads(data)
