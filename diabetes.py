#导入数据
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

df=pd.read_csv('C:\\Users\\py\\Documents\\Codex\\2026-08-11\\python\\outputs\\diabetes.csv')
print(df.head())
print(df.columns)
print(df.info())
print(df.describe())
print(df.isna().sum())
#查找0
print(df['Glucose'])
print((df['Glucose']==0).sum())
print((df['BloodPressure']==0).sum())
print((df['SkinThickness']==0).sum())
print((df['Insulin']==0).sum())
print((df['BMI']==0).sum())
#把筛选出的0替换缺失值,df['Glucose']=...把改完的结果放回 Glucose 这一列
df['Glucose']=df['Glucose'].replace(0,pd.NA)
print(df['Glucose'].isna().sum())
df['BloodPressure']=df['BloodPressure'].replace(0,pd.NA)
print(df['BloodPressure'].isna().sum())
df['SkinThickness']=df['SkinThickness'].replace(0,pd.NA)
print(df['SkinThickness'].isna().sum())
df['Insulin']=df['Insulin'].replace(0,pd.NA)
print(df['Insulin'].isna().sum())
df['BMI']=df['BMI'].replace(0,pd.NA)
print(df['BMI'].isna().sum())
#用中位数填缺失值
df['Glucose']=df['Glucose'].fillna(df['Glucose'].median())
print(df['Glucose'].isna().sum())#Lets验证一下吧
df['BloodPressure']=df['BloodPressure'].fillna(df['BloodPressure'].median())
print(df['BloodPressure'].isna().sum())
df['SkinThickness']=df['SkinThickness'].fillna(df['SkinThickness'].median())
print(df['SkinThickness'].isna().sum())
df['Insulin']=df['Insulin'].fillna(df['Insulin'].median())
print(df['Insulin'].isna().sum())
df['BMI']=df['BMI'].fillna(df['BMI'].median())
print(df['BMI'].isna().sum())

print(df.shape)#查看当前行数
df=df.drop_duplicates()#去掉重复行
print(df.shape)
#保存csv,''保存文件名，index=false索引不写进去
df.to_csv('clean.csv',index=False)
df2=pd.read_csv('clean.csv')
print(df2.shape)
#value_counts计算总数
print(df['Outcome'].value_counts())
#患病率
print(268/768)
#groupby mean求平均值
print(df.groupby('Outcome')[['Glucose','BMI','Age']].mean())
#通过分组比较发现，患病组平均年龄约 37 岁，比未患病组约 31 岁大 6 岁；平均血糖约 142，明显高于未患病组的 111，说明血糖和年龄都与糖尿病风险相关。
import matplotlib.pyplot as plt
plt.figure()
df['Age'].hist()
plt.savefig('age_hist.png')
plt.figure()
(df.groupby('Outcome')['Glucose'].mean().plot(kind='bar'))
plt.savefig('glucose_bar.png')
plt.figure()
(df.groupby('Outcome')['BMI'].mean().plot(kind='bar'))
plt.savefig('BMI_bar.png')
#热力图
import seaborn as sns
plt.figure()
corr=df.corr()
sns.heatmap(corr,annot=True,cmap='coolwarm')
plt.savefig('corr_heatmap.png')