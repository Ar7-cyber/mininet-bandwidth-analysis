import pandas as pd

df = pd.read_csv('../results/results.csv')

print("\nAverage Throughput:")
print(df.groupby('Topology')['Throughput'].mean())

print("\nObservations:")
for index, row in df.iterrows():
    print(f"{row['Topology']} → {row['Observation']}")
