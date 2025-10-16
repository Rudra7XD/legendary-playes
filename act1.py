import pandas as pd
import numpy as np

exam_data = {'name': ['kl rahul', 'rohit', 'dhoni', 'hardik', 'jadeja', 'ashwin', 'bumrah'],
             'score': [186, 268, 43, 50, 71, 35, 31],
                'attempts': [1, 2, 1, 2, 3, 1, 1],
                'man of_the_match': ['yes', 'yes', 'no', 'yes', 'no', 'no', 'yes']}
lables = ['klassical rahul','hitman','captain cool','the t20 guy','jaddu','ash','bum bum ']

df = pd.DataFrame(exam_data,index=lables)   
print("sumarry of thr legendary players")
print(df.info())