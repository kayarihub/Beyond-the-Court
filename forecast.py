import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from pathlib import Path
d=pd.read_csv(Path(__file__).parent/"data/games.csv")
d["occupancy"]=d.attendance/d.capacity
features=["weekend","premium"]
train=d[d.game<=30]; test=d[d.game>30]
model=LinearRegression().fit(train[features],train.occupancy)
pred=(model.predict(test[features]).clip(0,1)*test.capacity)
baseline=train.occupancy.mean()*test.capacity
print("Holdout games:",len(test))
print("Model MAE:",round(mean_absolute_error(test.attendance,pred),1))
print("Baseline MAE:",round(mean_absolute_error(test.attendance,baseline),1))
# Synthetic demonstration, not a validated real-world NBA forecast.
