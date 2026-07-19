import os
import sys

# Ensure that the root directory of the application is in python's system path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data.seed_data import seed_initial_data
from services.store_system import run_store_system

def main():
    print("Initializing FreshBasket Datastore...")
    seed_initial_data()
    run_store_system()

if __name__ == "__main__":
    main()
