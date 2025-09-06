import os
import pandas as pd
import matplotlib.pyplot as plt

# 1. 指定包含所有 .data 文件的根文件夹
root_folder = '/data/train'

# 2. 将所有数据都存在各自的DataFrame中
mac_df = pd.read_csv("/data/train/220V1Amac/1686550995i.data", names=["mac"], na_values=['?'])
asus_df = pd.read_csv("/data/train/220V3.5A华硕天选4/天选4/1686555489i.data", names=["Asus"], na_values=['?'])
water_df = pd.read_csv("/data/train/220V800W饮水机/1686555017i.data", names=["water"], na_values=['?'])
microwave_df = pd.read_csv("/data/train/220V1150W微波炉/1686554404i.data", names=["microwave"], na_values=['?'])
heater_df = pd.read_csv("/data/train/220V1500W电暖器/1686553373i.data", names=["heater"], na_values=['?'])
kettle_df = pd.read_csv("/data/train/220V1800W烧水壶/1686551532i.data", names=["kettle"], na_values=['?'])
paper_df = pd.read_csv("/data/train/220V碎纸机/1686553884i.data", names=["paper"], na_values=['?'])

phone_df = pd.DataFrame()
for root, dirs, files in os.walk("/data/train/手机/华为P30PRO手机"):
    for file in files:
        if file.endswith(".data"):
            file_path = os.path.join(root, file)
            column_name = file.split(".")[0]
            column_data = pd.read_csv(file_path, names=[column_name], na_values=['?'])
            phone_df = pd.concat([phone_df, column_data], axis=1)
#用中位数填补null value
for col in phone_df:
    if phone_df[col].isnull().sum() > 0:
        phone_df[col].fillna(phone_df[col].mean(), inplace=True)

bike_df = pd.DataFrame()
for root, dirs, files in os.walk("/data/train/电动车48V2.8A"):
    for file in files:
        if file.endswith(".data"):
            file_path = os.path.join(root, file)
            column_name = file.split(".")[0]
            column_data = pd.read_csv(file_path, names=[column_name], na_values=['?'])
            bike_df = pd.concat([bike_df, column_data], axis=1)
for col in bike_df:
    if bike_df[col].isnull().sum() > 0:
        bike_df[col].fillna(bike_df[col].mean(), inplace=True)

computer_df = pd.DataFrame()
for root, dirs, files in os.walk("/data/train/电脑/thinkpadX1nano充电（笔记本电脑）"):
    for file in files:
        if file.endswith(".data"):
            file_path = os.path.join(root, file)
            column_name = file.split(".")[0]
            column_data = pd.read_csv(file_path, names=[column_name], na_values=['?'])
            computer_df = pd.concat([computer_df, column_data], axis=1)

fan_df = pd.DataFrame()
for root, dirs, files in os.walk("/data/train/电风扇/电风扇3挡"):
    for file in files:
        if file.endswith(".data"):
            file_path = os.path.join(root, file)
            column_name = file.split(".")[0]
            column_data = pd.read_csv(file_path, names=[column_name], na_values=['?'])
            fan_df = pd.concat([fan_df, column_data], axis=1)



# 5. 进行数据分析
# 在这里，你可以使用 Pandas 和其他库进行数据分析，如前面的示例所示'
