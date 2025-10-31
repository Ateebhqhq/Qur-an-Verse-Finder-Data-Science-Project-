#!/usr/bin/env python

import pandas as pd
import sys
import textwrap


def load_quran_data(csv_file):
    """
    Loading the Qur'anic data from the csv file.
    """

    try:
        df = pd.read_csv(csv_file)
        print(f"The data has been loaded.")
        return df

    except FileNotFoundError as e:
        print(f"File not found: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"Error found, {e}")
        sys.exit(1)


    
def search_ayah(keyword, df):
    """
    Searching the Qur'anic ayah through the database.
    """

    try:
        result = df[
            df["Topic"].str.contains(keyword, case=False) |
            df["Verse (English)"].str.contains(keyword, case=False)
        ]
        return result

    except Exception as e:
        print(f"Error spotted: {e}")
        sys.exit(1)


def display_ayah(result):
    """
    Displaying the Qur'anic ayah.
    """

    try:
        for index, row in result.iterrows():
            print(f"Topic: {row['Topic']}")
            print(textwrap.fill(f"Verse (Arabic) {row['Verse (Arabic)']}", width = 100))
            print(textwrap.fill(f"Verse (English) {row['Verse (English)']}", width = 50))
            print(textwrap.fill(f"Reference, {row['Reference']}", width = 20))

    except Exception as e:
        print(f"Error found: {e}")
        sys.exit(1)


if __name__ == "__main__":

    csv_file = 'quran.csv'
    print(f"-------------------------------")
    print(f"Welcome to Qur'anic Ayah Finder")

    loaded_df = load_quran_data(csv_file)


    while True:
        user_input = input(f"Enter the keyword you want the Qur'anic ayah to be based upon. (Press 'q' to quit)\n")
        updated_user_input = user_input.lower().strip()
        if updated_user_input == 'q':
            print("Quitting the program.")
            break

        searched_data = search_ayah(updated_user_input, loaded_df)
        display_ayah(searched_data)

        

