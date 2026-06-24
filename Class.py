class Animal:
    def __init__(self, name):
        self.name = name # К всех животных есть имя

    def speak(self):
        # Общий метод, который будет переопределен в наследниках
        return f"{self.name} издает какой-то звук"

    def sleep(self):
        # Обычный метод,не будет переопределяться
        return f"{self.name} спит."

# Произодный класс (наследник)
class Dog(Animal): # в скобках указываем, от кого наследуется
    def speak(self):
        # Переопределяем метод speak
        return f"{self.name} говорит: ГАВ-ГАВ!"

    def fetch(self, item):
        # новый метод, которого нет в базовом классе
        return f"{self.name} бежит и приносит {item}."

# Тестовая программа
if __name__ == "__main__":
    print("=== Демонстрцаия работы методов ===")

    # 1. Объект базового класса
    generic_animal = Animal("Зверек")
    print(generic_animal.speak()) # вызов базового метода speak
    print(generic_animal.sleep()) # вызов метода sleep
    print()

    # 2. Объект производного класса
    dog = Dog("Бобик")
    print("Производный класс (Dog):")
    print(dog.sleep()) # унаследованный метод без изменений
    print(dog.speak()) # переопределённый метод
    print(dog.fetch("палку")) # собственный метод наследника

    # Дополнительно: проверка, что Dog действительно является Animal
    print("\nПроверка типа:")
    print(f"dog является Animal? {isinstance(dog, Animal)}")
    print(f"dog является Dog?    {isinstance(dog, Dog)}")

    # Чтобы окно не закрылось само
    input("\nНажмите Enter для выхода...")
