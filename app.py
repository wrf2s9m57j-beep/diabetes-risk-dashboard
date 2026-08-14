import streamlit as st

st.title("糖尿病风险数据分析看板")
import pandas as pd

df = pd.read_csv("clean.csv")
age_max=st.sidebar.slider('最大年龄',21,81,81)
df=df[df['Age']<=age_max]
      
st.dataframe(df)
#streamlit面板
import matplotlib.pyplot as plt
plt.figure()
df.groupby('Outcome')['Glucose'].mean().plot(kind='bar')
st.pyplot(plt)
plt.figure()
df.groupby('Outcome')['Age'].hist()
st.pyplot(plt)
plt.figure()
df.groupby('Outcome')['BMI'].mean().plot(kind='bar')
st.pyplot(plt)
import seaborn as sns
plt.figure()
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
st.pyplot(plt)
#指标卡
st.metric('样本量',df.shape[0])
st.metric("患病率", round(df['Outcome'].mean(), 4))   
st.metric("平均血糖", round(df['Glucose'].mean(), 2))
st.metric("平均BMI", round(df['BMI'].mean(), 2))