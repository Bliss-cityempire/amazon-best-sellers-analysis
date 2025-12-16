import pandas as pd
import os # <-- IMPORT THE 'OS' MODULE

# --- Configuration for Output ---
OUTPUT_DIR = "output"
# --- End Config ---

# --- Robustly Create Output Directory ---
# Creates the directory if it doesn't exist.
# exist_ok=True prevents an error if the directory is already there.
os.makedirs(OUTPUT_DIR, exist_ok=True)
# ----------------------------------------

# --- Data Loading and Exploration (Steps 1-3) ---
df = pd.read_csv('bestsellers.csv')

# Get the first 5 rows of the spreadsheet
print(df.head())

# Get the shape of the spreadsheet
print(df.shape)

# Get the column names of the spreadsheet
print(df.columns)

# Get summary statistics for each column
print(df.describe())

# --- Data Cleaning and Transformation (Steps 4-5) ---
df.drop_duplicates(inplace=True)

df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)

# Ensure the column exists before casting (a good practice, though 'Price' is in the original file)
if "Price" in df.columns:
    df["Price"] = df["Price"].astype(float)

# --- Analysis ---
author_counts = df['Author'].value_counts()
print("\n--- Top Author Counts ---")
print(author_counts)

avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print("\n--- Average Rating by Genre ---")
print(avg_rating_by_genre)


# --- Export the Results (Step 6) ---
print(f"\nExporting results to the '{OUTPUT_DIR}' directory...")

# Export top selling authors to a CSV file
author_counts.head(10).to_csv(f"{OUTPUT_DIR}/top_authors.csv")

# Export average rating by genre to a CSV file
avg_rating_by_genre.to_csv(f"{OUTPUT_DIR}/avg_rating_by_genre.csv")

print("Export complete!")