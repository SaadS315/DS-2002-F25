import os
import pandas as pd
import json
import sys

def _load_lookup_data(lookup_dir):
    all_lookup_df = []
    for x in os.listdir(lookup_dir): 
        if x.endswith(".json"):
            file_path = os.path.join(lookup_dir, x)
        
            with open(file_path, "r") as f:
                data = json.load(f)
        
            df = pd.json_normalize(data['data'])
            #print(df.columns)

            def get_market_value(row):
                holo = row.get('tcgplayer.prices.holofoil.market')
                normal = row.get('tcgplayer.prices.normal.market')
                if pd.notna(holo):
                    return holo
                elif pd.notna(normal):
                    return normal
                else:
                    return 0.0

            df['card_market_value'] = df.apply(get_market_value, axis=1)
    
            df = df.rename(columns = {"id": "card_id", "set.id": "set_id", "name": "card_name", "number": "card_number", "set.name": "set_name"})

            required_cols = ['card_id', 'card_name', 'card_number', 'set_id', 'set_name', 'card_market_value']
            all_lookup_df.append(df[required_cols].copy()) 

    lookup_df = pd.concat(all_lookup_df) 
    lookup_df = lookup_df.sort_values(by = "card_market_value", ascending = False)
    lookup_df = lookup_df.drop_duplicates(subset=['card_id'], keep='first')  
    return lookup_df
def _load_inventory_data(inventory_dir): 
    inventory_data = []
    for x in os.listdir(inventory_dir): 
        if x.endswith(".csv"): 
            file_path = os.path.join(inventory_dir, x) 
            dataframe = pd.read_csv(file_path)
            inventory_data.append(dataframe)
    
    if inventory_data == []:
        return pd.DataFrame() 
    
    inventory_df = pd.concat(inventory_data, ignore_index=True) 

    inventory_df['card_id'] = inventory_df['set_id'].astype(str) + '-' + inventory_df['card_number'].astype(str) 

    return inventory_df 
    


def update_portfolio(inventory_dir, lookup_dir, output_file): 
    lookup_df = _load_lookup_data(lookup_dir) 
    inventory_df = _load_inventory_data(inventory_dir) 

    if inventory_df.empty: 
        print("Error", file = sys.stderr) 
        required_cols = ['card_id', 'card_name', 'card_number', 'set_id', 'set_name', 'card_market_value', 'quantity']
        empty_df = pd.DataFrame(columns=required_cols)
        empty_df.to_csv(output_file, index=False) 
        return  

    merged_df = pd.merge(inventory_df, lookup_df[['card_id', 'card_name', 'card_number', 'set_id', 'set_name', 'card_market_value']],
    on='card_id',
    how='left') 
    merged_df['card_market_value'] = merged_df['card_market_value'].fillna(0.0)
    merged_df['set_name'] = merged_df['set_name'].fillna('NOT_FOUND') 
    
    merged_df['index'] = (merged_df['binder_name'].astype(str) + 
    merged_df['page_number'].astype(str) + 
    merged_df['slot_number'].astype(str))  
    #print(merged_df.columns)
    final_cols = [
    'index', 'card_id', 'card_name_y', 'card_number_y',
    'set_id_y', 'set_name', 'card_market_value',
    'binder_name', 'page_number', 'slot_number'] 

    merged_df[final_cols].to_csv(output_file, index = False) 

    print("Success") 

def main(): 
    update_portfolio('./card_inventory/', './card_set_lookup/', 'card_portfolio.csv') 

def test(): 
    update_portfolio('./card_inventory_test/', './card_set_lookup_test/', 'test_card_portfolio.csv') 

if __name__ == "__main__": 
    print("Starting script in test mode", file = sys.stderr)
    test()







