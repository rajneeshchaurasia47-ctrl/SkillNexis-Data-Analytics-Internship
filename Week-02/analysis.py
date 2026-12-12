import pandas as pd
import sqlite3
from pathlib import Path
import sys

source = Path(sys.argv[1] if len(sys.argv)>1 else 'global_superstore_2016.xlsx')
if source.suffix.lower() == '.xlsx':
    pd.read_excel(source, sheet_name='Orders').to_csv('orders.csv', index=False)
    source = Path('orders.csv')
df = pd.read_csv(source)
df.info()
print(df.head())
print('Missing values before cleaning:', df.isna().sum())
print('Duplicates:', df.duplicated().sum())
df = df.drop_duplicates().dropna(subset=['Order ID','Customer ID','Category','Sales']).copy()
df['Postal Code'] = df['Postal Code'].fillna('Unknown')
print('Category revenue:', df.groupby('Category')['Sales'].sum())
print('Sorted data:', df.sort_values(['Category','Sales'], ascending=[True,False]).head(10))
print('Correlation:', df[['Sales','Quantity','Discount','Profit','Shipping Cost']].corr())
orders = df[['Order ID','Customer ID','Category','Sales','Profit','Quantity']].rename(columns=lambda c:c.lower().replace(' ','_'))
customers = df[['Customer ID','Customer Name']].drop_duplicates('Customer ID').rename(columns=lambda c:c.lower().replace(' ','_'))
with sqlite3.connect('retail.db') as conn:
    orders.to_sql('orders',conn,if_exists='replace',index=False)
    customers.to_sql('customers',conn,if_exists='replace',index=False)
    for query in Path(__file__).with_name('queries.sql').read_text().split(';'):
        if query.strip():
            print(pd.read_sql_query(query,conn).to_string(index=False))
