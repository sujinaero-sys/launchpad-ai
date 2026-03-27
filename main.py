from src.data.data_loader import load
from src.data.preprocess import process
from src.models.train import train

df=load()
X,y=process(df)
train(X,y)

print("MODEL READY ??")
