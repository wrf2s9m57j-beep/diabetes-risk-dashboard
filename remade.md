# 糖尿病风险数据分析看板

## 项目简介
用 Python 对糖尿病公开数据做清洗、统计分析和可视化，并用 Streamlit 做成可交互看板。

## 技术栈
Python、Pandas、Matplotlib、Seaborn、Streamlit

## 数据
Pima 糖尿病公开数据集，共 768 行、9 列。

## 数据处理
1. 识别血糖、血压、BMI 等指标中的 0 为隐藏缺失值
2. 替换为缺失值后用中位数填充
3. 检查并去重

## 主要发现
- 患病率约 34.9%
- 患病组平均血糖约 142.1，高于未患病组的 110.7
- 血糖与糖尿病风险相关性最强，约 0.49

## 如何运行
1. 安装依赖：`pip install pandas matplotlib seaborn streamlit`
2. 运行：`streamlit run app.py`

## 项目文件
- app.py：Streamlit 看板
- diabetes.py：数据分析过程
- clean.csv：清洗后的数据
- age_hist.png / glucose_bar.png / BMI_bar.png / corr_heatmap.png：分析图表