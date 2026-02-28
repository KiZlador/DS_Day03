Сначала запускаем команды из financial.py
Далее из financial_enhanced.py
python -m cProfile -s ncalls financial.py 'MSFT' 'Total Revenue' > profiling-ncalls.txt
(сортируем по кол-ву вызова)
Далее sort-script.py (Сначала вводим команду, потом запускаем)