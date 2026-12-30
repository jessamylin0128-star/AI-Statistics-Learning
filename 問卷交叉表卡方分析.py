import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency

# 僅使用已彙總的交叉表次數，不包含任何個別問卷紀錄
data = np.array([
    [17, 28, 59, 5],
    [5, 50, 164, 7],
    [3, 8, 57, 2],
    [0, 4, 122, 25],
    [0, 2, 75, 17]
])

chi2, p, df, expected = chi2_contingency(data, correction=False)
n = data.sum()
cramers_v = np.sqrt(chi2 / (n * min(data.shape[0] - 1, data.shape[1] - 1)))

print("有效樣本數：", n)
print("Pearson 卡方值：", round(chi2, 3))
print("自由度：", df)
print("p-value：", p)
print("Cramer's V：", round(cramers_v, 3))
print("\n期望次數：")
print(pd.DataFrame(expected).round(3))
print("\n列百分比（%）：")
print(pd.DataFrame(data / data.sum(axis=1, keepdims=True) * 100).round(2))
