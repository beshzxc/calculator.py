class Calculator:
    """Класс для выполнения базовых арифметических операций над двумя числами."""
    
    def __init__(self, num1, num2):
        """
        Инициализация объекта калькулятора.
        
        Args:
            num1 (int/float): Первое число
            num2 (int/float): Второе число
        """
        self.num1 = num1
        self.num2 = num2
    
    def add(self):
        """
        Выполнение операции сложения.
        
        Returns:
            int/float: Сумма двух чисел
        """
        return self.num1 + self.num2
    
    def subtract(self):
        """
        Выполнение операции вычитания.
        
        Returns:
            int/float: Разность первого и второго числа
        """
        return self.num1 - self.num2
    
    def multiply(self):
        """
        Выполнение операции умножения.
        
        Returns:
            int/float: Произведение двух чисел
        """
        return self.num1 * self.num2
    
    def divide(self):
        """
        Выполнение операции деления.
        
        Returns:
            float: Частное от деления первого числа на второе
            
        Raises:
            ZeroDivisionError: Если происходит деление на ноль
        """
        if self.num2 == 0:
            raise ZeroDivisionError("Ошибка: деление на ноль недопустимо")
        return self.num1 / self.num2


def main():
    """Пример использования класса Calculator."""
    
    print("=== Тестирование класса Calculator ===\n")
    
    # Пример из ТЗ
    print("1. Пример из технического задания:")
    calc1 = Calculator(20, 4)
    print(f"   Создание: calc = Calculator(20, 4)")
    print(f"   calc.add() → {calc1.add()}")
    print(f"   calc.subtract() → {calc1.subtract()}")
    print(f"   calc.multiply() → {calc1.multiply()}")
    print(f"   calc.divide() → {calc1.divide()}")
    
    # Тестовые сценарии из раздела 9
    print("\n2. Проверка работоспособности:")
    calc2 = Calculator(10, 2)
    print(f"   Создание: calc = Calculator(10, 2)")
    print(f"   10 + 2 = {calc2.add()}")
    print(f"   10 - 2 = {calc2.subtract()}")
    print(f"   10 * 2 = {calc2.multiply()}")
    print(f"   10 / 2 = {calc2.divide()}")
    
    # Тестирование с вещественными числами
    print("\n3. Тестирование с вещественными числами:")
    calc3 = Calculator(7.5, 2.5)
    print(f"   Создание: calc = Calculator(7.5, 2.5)")
    print(f"   7.5 + 2.5 = {calc3.add()}")
    print(f"   7.5 - 2.5 = {calc3.subtract()}")
    print(f"   7.5 * 2.5 = {calc3.multiply()}")
    print(f"   7.5 / 2.5 = {calc3.divide()}")
    
    # Тестирование обработки деления на ноль
    print("\n4. Тестирование обработки деления на ноль:")
    calc4 = Calculator(10, 0)
    print(f"   Создание: calc = Calculator(10, 0)")
    try:
        result = calc4.divide()
        print(f"   10 / 0 = {result}")
    except ZeroDivisionError as e:
        print(f"   10 / 0 → {e}")
    
    # Независимость объектов
    print("\n5. проверка независимости объектов:")
    calc5 = Calculator(100, 50)
    calc6 = Calculator(3, 7)
    print(f"   объект 1 (100, 50): add() = {calc5.add()}")
    print(f"   объект 2 (3, 7): add() = {calc6.add()}")
    print("   результаты разные, объекты независимы ✓")


if __name__ == "__main__":
    main()