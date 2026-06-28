Write-Host "Installing data..."

# Ví dụ tải file
Invoke-WebRequest `
    -Uri "https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce" `
    -OutFile "data/raw/dataset.zip"

Expand-Archive data/raw/dataset.zip data/raw