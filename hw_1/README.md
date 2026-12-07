# Приложение для анализа автомобилей

Проект позволяет выбрать подходящий автомобиль по марке, модели и возрасту и проанализировать изменения цены на него, количество поломок и предыдущих владельцев, а также оценить риск поломок. Также пользователь может отредактировать данные и составить список избранных машин.

## Источник данных

Датасет взят с сайта Kaggle. В нем 100000 строк. В оригинальном датасете было 437 столбцов, из которых в проект отобрано 20 наиболее интересных и информативных. Список выбранных столбцов:

01. vehicle_id                       Идентификатор автомобиля
02. make                             Марка
03. model_variant                    Модификация модели
04. model_year                       Год выпуска
05. body_type                        Тип кузова
06. vehicle_segment                  Сегмент автомобиля
07. vehicle_condition                Состояние автомобиля
08. crash_test_rating                Оценка по результатам краш-тестов
09. breakdown_count                  Количество поломок
10. number_of_previous_owners        Количество предыдущих владельцев
11. original_price                   Первоначальная цена
12. purchase_price                   Цена покупки
13. current_market_price             Текущая рыночная цена 
14. listing_price                    Цена по объявлению
15. dealer_price                     Цена у дилера
16. private_seller_price             Цена у частного продавца
17. warranty_status                  Статус гарантии
18. warranty_years                   Срок гарантии
19. warranty_remaining_years         Оставшийся срок гарантии
20. accident_risk_score              Оценка риска ДТП

Ссылка на оригинальный датасет: https://www.kaggle.com/datasets/datascikhan/cars-dataset/data

После скачивания необходимо положить файл cars_dataset.csv в папку hw_1/backend/data в корне проекта.

## Установка зависимостей

Для начала в корне проекта нужно создать виртуальное окружение:

```bash
python -m venv venv
```

И активировать его на Linux:

```bash
source venv/bin/activate
```

или на Windows:

```bash
source venv/Scripts/activate
```

Далее переходим в папку проекта и устанавливаем зависимости:

```bash
cd hw_1
python -m pip install -r requirements.txt
```

## Запуск приложения

Для запуска приложения используются 2 терминала. Каждый из них стартует из корневой папки. В первом запускается FastAPI:

```bash
cd hw_1/backend
uvicorn api:app
```

Во втором запускается Streamlit:

```bash
cd hw_1/frontend
streamlit run cars_dataset.py
```

Для остановки нужно использовать комбинацию клавиш Ctrl+C в обоих терминалах.

## Список эндпоинтов

1. Стартовая страница '/'

```bash
curl http://localhost:8000/
```

2. Проверка работоспособности '/health'

```bash
curl http://localhost:8000/health
```

3. Передача датасета в Streamlit 'load_data'

```bash
curl http://localhost:8000/load_data
```

4. Просмотр избранного '/get_wish'

```bash
curl http://localhost:8000/get_wish
```

5. Добавление автомобиля в избранное '/add_wish'

```bash

curl -X POST http://localhost:8000/add_wish -H "Content-Type: application/json" -d '{"vehicle_id": "V00000001"}'
```

6. Удаление автомобиля из избранного '/del_wish'

```bash
curl -X DELETE http://localhost:8000/del_wish -H "Content-Type: application/json" -d '{"vehicle_id": "V00000001"}'
```

Эндпоинты 1-4 также можно вызвать в браузере по адресу http://localhost:8000. Для 5-6 используется только curl или соответствующие кнопки в приложении.