# Endüstriyel Sensör Verisi Analizi ve Raporlama
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Simülasyon Verisi Oluşturma
np.random.seed(42)
tarih = pd.date_range(start='2025-01-01', periods=100, freq='H')
sensor1 = np.random.normal(loc=50, scale=5, size=100)
sensor2 = np.random.normal(loc=70, scale=8, size=100)
sensor3 = np.random.normal(loc=90, scale=10, size=100)

df = pd.DataFrame({
    'Tarih': tarih,
    'Sensor_1': sensor1,
    'Sensor_2': sensor2,
    'Sensor_3': sensor3
})

# 2. Temizlik ve Ön Analiz
print("Eksik veri kontrolü:")
print(df.isnull().sum())
print("\nİstatistiksel özet:")
print(df.describe())

# Outlier tespiti
print("\nOutlier sayıları:")
for col in ['Sensor_1', 'Sensor_2', 'Sensor_3']:
    mean = df[col].mean()
    std = df[col].std()
    outliers = df[(df[col] < mean - 3*std) | (df[col] > mean + 3*std)]
    print(f"{col}: {len(outliers)} outlier")

# 3. Analiz ve Görselleştirme
plt.figure(figsize=(12,6))
plt.plot(df['Tarih'], df['Sensor_1'], label='Sensor 1')
plt.plot(df['Tarih'], df['Sensor_2'], label='Sensor 2')
plt.plot(df['Tarih'], df['Sensor_3'], label='Sensor 3')
plt.xlabel('Tarih')
plt.ylabel('Değer')
plt.title('Sensör Verisi Zaman Serisi')
plt.legend()
plt.show()

plt.figure(figsize=(6,5))
sns.heatmap(df[['Sensor_1', 'Sensor_2', 'Sensor_3']].corr(), annot=True, cmap='coolwarm')
plt.title('Sensörler Arası Korelasyon')
plt.show()

# 4. Özet Raporlama
summary = df[['Sensor_1', 'Sensor_2', 'Sensor_3']].agg(['mean','max','min'])
summary.to_csv('sensor_summary.csv')
print("Özet rapor oluşturuldu: sensor_summary.csv")

# 5. Opsiyonel: Basit uyarı sistemi
for col in ['Sensor_1', 'Sensor_2', 'Sensor_3']:
    threshold_high = df[col].mean() + 2*df[col].std()
    threshold_low = df[col].mean() - 2*df[col].std()
    alerts = df[(df[col] > threshold_high) | (df[col] < threshold_low)]
    if not alerts.empty:
        print(f"\n{col} için uyarılar tespit edildi:")
        print(alerts[['Tarih', col]])
