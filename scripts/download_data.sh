#!/bin/bash
# Download the IEEE-CIS Fraud Detection dataset from Kaggle.
# Requires: kaggle CLI installed and ~/.kaggle/kaggle.json credentials.

set -e  

echo "Downloading IEEE-CIS Fraud Detection dataset..."

kaggle competitions download \
    -c ieee-fraud-detection \
    -p data/raw/

echo "Unzipping..."
cd data/raw/
unzip -o ieee-fraud-detection.zip
rm ieee-fraud-detection.zip
cd ../..

echo "Done. Files in data/raw/:"
ls -lh data/raw/