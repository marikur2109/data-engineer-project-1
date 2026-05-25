# Анализ ресторанных чаевых

## Цель проекта
Проанализировать датасет ресторанных чаевых, выявить закономерности:
- В какие дни оставляют больше чаевых?
- Как сумма счета влияет на чаевые?
- Кто щедрее — мужчины или женщины?

## Технологии
- Python (Pandas, SQLite3)
- SQL (аналитические запросы)
- Визуализация (Matplotlib, Seaborn)

## Структура проекта
```=data-engineer-project/
├── main.py              
├── requirements.txt     
├── README.md           
└── .gitignore          
```

# Визуализация

- tips_by_day.png — средние чаевые по дням
- tips_bill.png — зависимость чаевых от суммы счета

## Запуск
```bash
# 1. Клонировать репозиторий
git clone https://github.com/marikur2109/data-engineer-project-1.git

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Запустить проект
python main.py