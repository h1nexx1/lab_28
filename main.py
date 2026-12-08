
import re
import json
from typing import Optional

# Шаг 0: Заготовка для хранения разрешенных инструментов
TOOLS = {
    'price': lambda x: x * 200,
    'hours': lambda _: '12:00–21:00',
}

# Шаг 3: Планировщик
def planner(task: str) -> tuple[str, Optional[int]]:
    # Приведение всего текста к нижнему регистру
    text = task.lower()
    
    # Поиск стоимости (цены)
    if 'стоимость' in text or 'цена' in text:
        # Регулярка находит числа с опциональным знаком минус
        match = re.search(r'-?\d+', text)
        return ('price', int(match.group()) if match else None)
    
    # Поиск информации о часах работы
    elif 'открыто' in text or 'расписание' in text:
        return ('hours', None)
    
    # Все остальные запросы считаем неопределенными
    else:
        return ('unknown', None)

# Шаг 4: Исполнитель
def executor(name: str, arg: Optional[any]) -> any:
    # Проверка наличия инструмента в списке разрешенных
    if name not in TOOLS:
        raise ValueError(f'Инструмент "{name}" запрещён или неизвестен.')
    
    # Вызываем соответствующую функцию
    return TOOLS[name](arg)

# Шаг 5: Проверяющий
def reviewer(name: str, value: any) -> bool:
    # Проверка формата цены
    if name == 'price':
        return isinstance(value, int) and 200 <= value <= 1600
    
    # Проверка формата времени работы
    elif name == 'hours':
        return value == '12:00–21:00'
    
    # Остальные запросы считаем неопределёнными
    else:
        return False

# Основной цикл обработки запросов
if __name__ == '__main__':
    while True:
        try:
            # Запрашиваем ввод от пользователя
            user_input = input('\nВаш запрос: ')
            
            # Получаем результаты планирования
            result_planning = planner(user_input)
            
            # Обработка случая, когда запрос не распознан
            if result_planning[0] == 'unknown':
                print(f'Не удалось распознать ваш запрос "{user_input}". Попробуйте снова.')
                continue
            
            # Выполняем инструмент
            output_value = executor(result_planning[0], result_planning[1])
            
            # Проверяем корректность результата
            valid_result = reviewer(result_planning[0], output_value)
            
            # Отображение результата
            if valid_result:
                print(f'\nРезультат: {output_value}')
            else:
                print(f'\nОшибка проверки: результат "{output_value}" некорректен.')
        
        except Exception as e:
            # Сообщаем об исключительной ситуации
            print(f'Возникла ошибка: {e}. Повторите попытку.')


### Что делает этот код?

Код реализует трехуровневую систему взаимодействия агента:
1. **Планировщик** — распознаёт намерение пользователя ("стоимость", "расписание"), извлекает числовой параметр (если нужно) и формирует команду.
   
2. **Исполнитель** — вызывает заранее заданную функцию (`TOOLS`) с полученным аргументом и возвращает результат.

3. **Проверяющий** — удостоверяется, что результат соответствует спецификации (формат и диапазон значений).

После каждого запроса программа запрашивает следующий ввод, позволяя пользователю повторять попытки или завершить работу.

Для запуска достаточно сохранить код в файл `main.py` и запустить через интерпретатор Python:

bash
python main.py


Программа ожидает запросы пользователя и выводит либо результат, либо ошибку проверки.