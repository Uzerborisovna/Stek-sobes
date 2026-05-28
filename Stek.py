class Stack:

    def __init__(self):
        #Создаём пустой список для хранения элементов стека
        self.items = []

    def is_empty(self):
        #Проверяет, пуст ли стек
        return self.items == []

    def push(self, item):
        #Добавляет элемент на вершину стека
        self.items.append(item)

    def pop(self):
        #Удаляет и возвращает верхний элемент стека
        return self.items.pop()

    def peek(self):
        #Показывает верхний элемент, не удаляя его
        return self.items[-1]

    def size(self):
        #Возвращает количество элементов в стеке
        return len(self.items)


def check_balance(text):

    #Проверяет, правильно ли расставлены скобки в строке

    stack = Stack()

    # Проходим по каждому символу в строке
    for symbol in text:
        # Если встретили открывающую скобку - добавляем в стек
        if symbol == '(' or symbol == '[' or symbol == '{':
            stack.push(symbol)

        # Если встретили закрывающую скобку
        elif symbol == ')' or symbol == ']' or symbol == '}':
            # Если стек пуст - значит закрывающая скобка лишняя
            if stack.is_empty():
                return False

            # Берём верхнюю открывающую скобку из стека
            top = stack.pop()

            # Проверяем, соответствует ли открывающая скобка закрывающей
            if symbol == ')' and top != '(':
                return False
            if symbol == ']' and top != '[':
                return False
            if symbol == '}' and top != '{':
                return False

    # В конце стек должен быть пустым (все скобки закрыты)
    return stack.is_empty()


# Простая программа для проверки
print("Проверка скобок в строке")
print("=" * 40)

# Тестовые примеры
test_strings = [
    "(((([{}]))))",
    "[([])((([[[]]])))]{()}",
    "{{[()]}}",
    "}{}",
    "{{[(])]}}",
    "[[{())}]"
]

print("\nТестовые примеры:")
for test in test_strings:
    if check_balance(test):
        print(f"{test} -> Сбалансированно")
    else:
        print(f"{test} -> Несбалансированно")

