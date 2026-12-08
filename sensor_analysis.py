# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 18:23:52 2026

@author: USER
"""

#To check if we need to download kaggle or can use spyder anaconda instead
import pandas as pd
print(pd.__version__)
#Since we see a number (2.2.2 here) after running this much, we proceed ahead.

#Load libraries we will use later: 
import pandas as pd
pd.set_option('display.max_rows',5)
#from learntools.core import binder; binder.bind(globals())
#from learntools.pandas.creating_reading_and_wriing import *
print("Setup complete.")
#The error occurs because learntools is Kaggle's exercise-checking library, not part of Pandas. Hence, we ruled them out here... 
#So we will practise all Pandas commands in Spyder, but for now using Kaggle's online notebook since we want automatic exercise checking through q1.check(), q2.check(), etc.

#TTYL!

"""
Great! ❤️ Task 1.1 completed: Kaggle Pandas, Indexing, Selecting & Assigning.

Task 1.2: Apply your knowledge
Open Spyder and create a DataFrame containing five sensors with the following columns:

sensor_id, x, y, coverage, active

Using what you just learned:
1. Display the first three sensors using iloc.
2. Select only sensor_id and coverage using loc.
3. Select sensors having coverage greater than 100.
4. Assign False to active for sensors having coverage below 100.
Choose your own numerical values. Try independently and send me your code. We'll use this as the beginning of your GitHub portfolio project.
"""

sensor_set=pd.DataFrame({'sensor_id':[1,2,3,4,5], 'x':[56,3,87,36,67], 'y':[7,3,43,56,78], 'coverage':[24,532,268,379,51], 'active':[1,0,0,1,1]})

sensor_set.iloc[:3]

sensor_set.loc[:,['coverage','sensor_id']]

sensor_set.loc[sensor_set.coverage>100]

sensor_set.loc[sensor_set.coverage < 100, 'active'] = 0
