import time

import numpy as np
import pandas as pd

# instead of using loops usd vectorized operations in pandas to improve performance

# create dataframe with 1 million rows
df = pd.DataFrame({"amount": np.random.randint(1, 1000, 1000000)})


# slow loop-based approach
start_time = time.time()
total = 0
for amount in df["amount"]:
    total += amount
print("loop sum:", total)
print("loop time:", time.time() - start_time)
# Fast vectorized approach
start_time = time.time()
total = df["amount"].sum()
print("vectorized sum:", total)
print("vectorized time:", time.time() - start_time)

# I wanna use multiprocessing to speed up the processing of large datasets. I will use the multiprocessing library to parallelize the computation of the sum of the "amount" column in the dataframe.
import multiprocessing


def parallel_sum(df, num_processes):
    # split the dataframe into chunks for each process
    chunk_size = len(df) // num_processes
    chunks = [df.iloc[i : i + chunk_size] for i in range(0, len(df), chunk_size)]
    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.map(lambda chunk: chunk["amount"].sum(), chunks)
    return sum(results)
