import os
import json
import datetime
from azure.cosmos import CosmosClient
from azure.storage.blob import BlobServiceClient

def main(mytimer):
    cosmos = CosmosClient.from_connection_string(os.environ['COSMOS_DB_CONNECTION'])
    container = cosmos.get_database_client('billingdb').get_container_client('records')
    blob_service = BlobServiceClient.from_connection_string(os.environ['BLOB_CONNECTION_STRING'])
    archive_container = blob_service.get_container_client('billing-archive')
    cutoff_date = datetime.datetime.utcnow() - datetime.timedelta(days=90)

    for item in container.query_items(
        query='SELECT * FROM c WHERE c.timestamp < @cutoff',
        parameters=[{'name': '@cutoff', 'value': cutoff_date.isoformat()}],
        enable_cross_partition_query=True):
        
        blob_client = archive_container.get_blob_client(f"{item['id']}.json")
        blob_client.upload_blob(json.dumps(item), overwrite=True)
        container.delete_item(item, partition_key=item['recordType'])
