import pandas as pd
import os

#Create a sample dataframe with coloumn names
data = {'Name' : ['Alice', 'Bob', 'Charlie', 'Eve'], 'Age' : [25,30,35, 18], 'City' :['New York', 'Los Angeles', 'Chicago', 'Delhi']}

#Create a dataframe
df = pd.DataFrame(data)

#Ensure 'data' directory exists
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Give the file path
file_path = os.path.join(data_dir, 'sample_data.csv')

#Save the dataframe to a a csv file
df.to_csv(file_path, index=False)