# Azure Cost Optimization - Serverless Billing Records

## Overview
This solution optimizes Azure Cosmos DB costs by archiving older billing records (>3 months) into Azure Blob Storage using Azure Functions, while keeping active data in Cosmos DB.

### Features
- Serverless & scalable
- No API changes
- No downtime
- Easy to deploy via Terraform

### Architecture
- Cosmos DB for hot data
- Azure Storage for archived data
- Azure Functions for archival & retrieval
- Draw.io diagram in `resources/architecture.drawio`

### Deployment
```bash
terraform init
terraform apply
```
