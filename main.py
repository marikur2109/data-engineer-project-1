import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('tips')

df = df.rename(columns = {
    'total_bill': 'bill_amount',
    'tip': 'tip_amount',
    'sex': 'gender',
    'smoker': 'is_smoker',
    'day': 'day',
    'time': 'time',
    'size': 'party_size'
})
print(f'Чеков всего: {len(df)}')
print(f'Названия колонок: {df.columns}')
print(df.head)

#удаляем дубликаты
df = df.drop_duplicates()

dbconn = sqlite3.connect('tips_restaurant.db')
df.to_sql('restaurant_tips', dbconn, if_exists = 'replace', index = False)

print(f'\nСредний счет и чаевые по дням:')
query1 = """
    SELECT 
        day,
        ROUND(AVG(bill_amount),2) as avg_bill_amount,
        ROUND(AVG(tip_amount),2) as avg_tip_amount,
        ROUND(AVG(tip_amount) / AVG(bill_amount) * 100, 2) as tip_percentage
    FROM restaurant_tips
    GROUP BY day
    ORDER BY avg_bill_amount DESC
"""
result1 = pd.read_sql(query1, dbconn)
print(result1.to_string(index = False))

print(f'\nCамые щедрые чаевые(процентное соотношение)')
query2 = """
    SELECT 
        bill_amount,
        tip_amount,
        ROUND((tip_amount / bill_amount) * 100, 2) as tip_percentage,
        day,
        gender
    FROM restaurant_tips
    ORDER BY tip_percentage DESC
    LIMIT 5
"""
result2 = pd.read_sql(query2, dbconn)
print(result2.to_string(index = False))

print(f'\nСравнение чаевых мужчин и женщин(процент от общего счета)')
query3 = """
    SELECT 
        bill_amount,
        tip_amount,
        ROUND((tip_amount / bill_amount) * 100, 2) as tip_percentage,
        gender
    FROM restaurant_tips
    ORDER BY tip_percentage DESC
    LIMIT 5
"""
result3 = pd.read_sql(query3, dbconn)
print(result3.to_string(index = False))

#блок анализа с использованием pandas
print(f'\nОбщая выручка: {df.bill_amount.sum()} у.е.'
      f'\nВсего чаевых: {df.tip_amount.sum():.2f} у.е.'
      f'\nСредний чек: {df.bill_amount.mean():.2f} у.е.'
      f'\nСредние чаевые: {df.tip_amount.mean():.2f}, у.е.'
      f'\nСредний процент чаевых: {(df.tip_amount.sum() / df.bill_amount.sum() * 100):.2f}')

#строим графики с использование matplotlib
plt.figure(figsize = (10,10))
sns.barplot(data=df, x='day', y='tip_amount')
plt.title('Средние чаевые по дням:')
plt.xlabel('День недели')
plt.ylabel('Чаевые, у.е.')
plt.savefig('tips_by_day.png')

plt.figure(figsize = (10,10))
plt.scatter(df['bill_amount'], df['tip_amount'], alpha = 0.5)
plt.title('Чаевые в зависимости от суммы счета')
plt.ylabel('Чаевые, у.е.')
plt.xlabel('Сумма счета, у.е.')
plt.grid(True, alpha=0.3)
plt.savefig('tips_bill.png')