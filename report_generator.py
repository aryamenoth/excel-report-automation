import pandas as pd

# Load dataset
df = pd.read_csv("HR_Analytics.csv")

print("Dataset Loaded Successfully!\n")

# Display first 5 rows
print(df.head())

# Remove duplicate rows
df_cleaned = df.drop_duplicates()

# Fill missing values
df_cleaned = df_cleaned.fillna("Unknown")

print("\nDataset cleaned successfully!")

# Generate summary if Department column exists
if "Department" in df_cleaned.columns:
    summary = df_cleaned.groupby("Department").size()

    print("\nDepartment Summary:")
    print(summary)

# Save cleaned dataset
df_cleaned.to_excel("cleaned_report.xlsx", index=False)

print("\nCleaned Excel report generated successfully!")