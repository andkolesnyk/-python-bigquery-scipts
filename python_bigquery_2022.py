import pandas as pd
import os
import re
import pandas_gbq
from google.oauth2 import service_account
import datetime
import numpy

credentials_json_path = 'alpine-keep-312708-4aa004fa026c.json'
GCP_Project_ID='alpine-keep-312708'


credentials = service_account.Credentials.from_service_account_file(
        credentials_json_path,
    )

data = pd.read_csv('covered_companies_id.csv')
print(data)
data_1=data.loc[data['TYPE'] == 'isin']
print(data_1)


data_2= data_1.rename(columns={'value':'ISIN'})
print(data_2)

# delete 2 columns
data_3= data_2.drop(['TYPE','ORIGIN'], axis=1)




query = """
        SELECT ISIN, LEI 
        FROM `alpine-keep-312708.lei_golden.Isins`
"""
df = pd.read_gbq(
        query,
        project_id=GCP_Project_ID,
        dialect='standard',
    )

left_merged = pd.merge(data_3, df,
                        how="left", on=["ISIN"])
left_merged.head()
left_merged.shape

#table = left_merged.set_index("ISIN", axis=1)
#inal_table = table.drop("NULL")

final_table = left_merged.loc[left_merged["ISIN"] != "NULL" ]



#df to csv
final_table.to_csv('final_table_444.csv', index=False)