import sys
import update_portfolio
import generate_summary

def run_production_pipeline():
    print("Starting production pipeline", file=sys.stderr) 

    print("Updating pipeline", file = sys.stderr)
    update_portfolio.main() 
    print("Running reporting step", file=sys.stderr)
    generate_summary.main() 
    print("Pipeline completed successfully", file = sys.stderr) 

if __name__ == "__main__":
    run_production_pipeline()
