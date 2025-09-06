import numpy as np
import pandas as pd

data_train = pd.read_csv("train.csv")    #读取训练数据
data_train.columns                       #展示数据数据的表头
data_train.info()
data_train.describe()