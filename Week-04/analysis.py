from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib.pyplot as plt
BASE=Path(__file__).resolve().parent
def run():
    d=pd.read_csv(BASE/'source.csv',keep_default_na=False)
    d.columns=d.columns.str.strip()
    for c in ['Segment','Country','Product','Discount Band']: d[c]=d[c].str.strip()
    d['Date']=pd.to_datetime(d.Date,format='%d-%b-%y',errors='coerce')
    nums=['Units Sold','Manufacturing Price','Sale Price','Gross Sales','Discounts','Sales','COGS','Profit']
    for c in nums: d[c]=pd.to_numeric(d[c],errors='coerce')
    n=len(d); d=d.drop_duplicates().dropna(subset=nums+['Date']).copy()
    d['Margin']=d.Profit.div(d.Sales.replace(0,np.nan)); d['Month']=d.Date.dt.strftime('%Y-%m')
    d.to_csv(BASE/'Cleaned_Data.csv',index=False)
    groups={c:d.groupby(c)[['Sales','Profit']].sum().sort_values('Sales',ascending=False) for c in ['Country','Product','Segment','Discount Band']}
    monthly=d.groupby('Month')[['Sales','Profit']].sum()
    cat=['Segment','Country','Product','Discount Band']; num=['Units Sold','Sale Price']
    train=d.Date<pd.Timestamp('2014-10-01'); test=~train
    prep=ColumnTransformer([('category',OneHotEncoder(handle_unknown='ignore'),cat),('numeric',PolynomialFeatures(2,include_bias=False),num)])
    model=make_pipeline(prep,Ridge(alpha=1,solver='lsqr'))
    model.fit(d.loc[train,cat+num],d.loc[train,'Sales']); pred=model.predict(d.loc[test,cat+num]); y=d.loc[test,'Sales']
    metrics={'MAE':mean_absolute_error(y,pred),'RMSE':mean_squared_error(y,pred)**.5,'R2':r2_score(y,pred),'Baseline MAE':mean_absolute_error(y,np.full(len(y),d.loc[train,'Sales'].mean()))}
    pd.DataFrame({'Actual':y,'Predicted':pred}).to_csv(BASE/'Predictions.csv',index=False)
    print(n,len(d),train.sum(),test.sum(),metrics)
    for name,series in [('monthly_sales',monthly.Sales),('country_sales',groups['Country'].Sales)]:
        ax=series.plot(kind='line' if name=='monthly_sales' else 'bar',figsize=(8,4),title=name.replace('_',' ').title()); ax.set_ylabel('Sales'); plt.tight_layout(); plt.savefig(BASE/(name+'.png')); plt.close()
    assert len(pred)==test.sum() and np.isfinite(pred).all()
    return d,groups,monthly,metrics
if __name__=='__main__': run()
