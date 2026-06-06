#!/bin/bash

set -e
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATA_DIR="$PROJECT_ROOT/data/raw"
ZIP_FILE="$DATA_DIR/brazilian-ecommerce.zip"

mkdir -p "$DATA_DIR"

curl -L -o "$DATA_DIR/brazilian-ecommerce.zip"\
  https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce

echo "Extracting dataset..."

unzip -o "$ZIP_FILE" -d "$DATA_DIR"

echo "Removing zip file..."

rm "$ZIP_FILE"

echo "Done!"