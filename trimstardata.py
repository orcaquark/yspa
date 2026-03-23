import pandas as pd

# Load the CSV file
df = pd.read_csv("/home/student/Downloads/star cluster.csv")

# Filter out rows where either Sloan_g or Sloan_r is above 16
filtered_df = df[(df['Sloan_g (SG)'] <= 16) & (df['Sloan_r (SR)'] <= 16)]

# Save the filtered data to a new CSV file
filtered_df.to_csv('filtered_output.csv', index=False)
