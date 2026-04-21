import numpy as np
import pandas as pd

def simulate_overlap():

    task1 = np.random.randint(0, 300, size = 10000)
    task2 = np.random.randint(0, 300, size = 10000)
    
    data = pd.DataFrame(
        {'task1_start': task1,
        'task2_start': task2,
        })

    data['overlap'] = np.where(np.abs(data.task1_start - data.task2_start) <=60, 1, 0)
    data['overlap'].mean()*1000*365

    return data['overlap']

