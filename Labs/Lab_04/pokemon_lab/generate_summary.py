import sys
import pandas as pd
import os

def generate_summary(portfolio_file):
    if not os.path.exists(portfolio_file):
        print("Error: File '" + portfolio_file + "' not found.", file=sys.stderr)
        sys.exit(1) 

    df = pd.read_csv(portfolio_file)
    if df.empty: 
        print("Dataframe is empty")
        return 
    total_portfolio_value = df["card_market_value"].sum()
    most_valuable_card = df.loc[df["card_market_value"].idxmax()]
    print("Total Portfolio Value: $" + f"{total_portfolio_value:,.2f}")
    print("Most Valuable Card: " + most_valuable_card['card_name_y'])
    print("Card ID: " + most_valuable_card['card_id'])
    print("Market Value: $" + f"{most_valuable_card['card_market_value']:,.2f}") 

def main(): 
    generate_summary("card_portfolio.csv") 

def test(): 
    generate_summary("test_card_portfolio.csv") 

if __name__ == "__main__": 
    test()