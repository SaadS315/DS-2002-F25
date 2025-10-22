#!/bin/bash
read -p "Enter TCG Card Set ID (e.g., base1, base4): " SET_ID 
if [ -z "$SET_ID" ]; then
    echo "Error: Set ID cannot be empty." >&2
    exit 1
fi 

OUTPUT_FILE="card_set_lookup/${SET_ID}.json"
echo "Fetching card data for set '$SET_ID'..." 

curl -s "https://api.pokemontcg.io/v2/cards?q=set.id:${SET_ID}" -o "$OUTPUT_FILE"
