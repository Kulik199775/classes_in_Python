"""
Задание 8.1.1
"""

class Vehicle:

    def __init__(self, name, mileage):
        self.name = name
        self.mileage = mileage

    def get_vehicle_type(self, wheels):

        if wheels == 2:
            return f'Это мотоцикл марки {self.name}'
        elif wheels == 3:
            return f'Это трицикл марки {self.name}'
        elif wheels == 4:
            return f'Это автомобиль марки {self.name}'
        else:
            return f'Я не знаю таких ТС марки {self.name}'

    def get_vehicle_advice(self):

        if self.mileage < 50000:
            return f'Неплохо {self.name} можно брать.'
        elif 50001 <= self.mileage < 100000:
            return f'{self.name} надо внимательно проверить.'
        elif 100001 <= self.mileage <= 150000:
            return f'{self.name} надо провести полную диагностику.'
        else:
            return f'{self.name} лучше не покупать.'

if __name__ == '__main__':
    vehicle1 = Vehicle('BMW', 25000)
    vehicle2 = Vehicle('Audi', 75000)
    vehicle3 = Vehicle('Harley-Davidson', 120000)
    vehicle4 = Vehicle('Toyota', 200000)

    vehicles = [vehicle1, vehicle2, vehicle3, vehicle4]

    print('--- Проверка методов ---')
    for i, vehicle in enumerate(vehicles, 1):
        print(f'\n --- Транспортное средство {i} ---')
        print(f'Марка: {vehicle.name}, Пробег: {vehicle.mileage} км.')
        print('Тип ТС:')
        print(f' - 2 колеса: {vehicle.get_vehicle_type(2)}')
        print(f' - 3 колеса: {vehicle.get_vehicle_type(3)}')
        print(f' - 4 колеса: {vehicle.get_vehicle_type(4)}')
        print(f' - 6 колес: {vehicle.get_vehicle_type(6)}')
        print()
        print(f'Совет: {vehicle.get_vehicle_advice()}')
print()
print()
"""
Задание 8.1.2
Вам необходимо создать класс на основе одной из 2х придуманных
вами на уроке абстракции. Прописать поля и методы а также
создать не менее 2х экземпляров данного класса которые будут эти
методы вызывать.
"""

class CoffeeMachine:
    def __init__(self, name, brand, has_cappuccinator, year, coffee_types):

        self.name = name
        self.brand = brand
        self.has_cappuccinator = has_cappuccinator
        self.year = year
        self.coffee_types = coffee_types
        self.need_cleaning = False
        self.need_filter_cleaning = False
        self.need_tray_cleaning = False

    def make_coffee(self, coffee_type):

        if coffee_type in self.coffee_types:
            self.need_cleaning = True
            self.need_tray_cleaning = True

            if coffee_type.lower() == 'капучино' and not self.has_cappuccinator:
                return f'Ошибка! {self.name} не может сделать {coffee_type} так как нет капучинатора.'

            return f'{self.brand} {self.name} готовит {coffee_type}'
        else:
            available_types = ', '.join(self.coffee_types)
            return f'Ошибка! {coffee_type} недоступен. Доступные виды: {available_types}'

    def start_cleaning(self):

        if self.need_cleaning:
            self.need_cleaning = False
            return f'{self.brand} {self.name} - промывка завершена! Машина чистая.'
        else:
            return f'{self.brand} {self.name} - промывка не требуется.'

    def clean_filter(self):

        if self.need_filter_cleaning:
            self.need_filter_cleaning = False
            return f'{self.brand} {self.name} - фильтры очищены!'
        else:
            return f'{self.brand} {self.name} - очистка фильтров не требуется.'

    def clean_trays(self):

        if self.need_tray_cleaning:
            self.need_tray_cleaning = False
            return f'{self.brand} {self.name} - лотки очищены!'
        else:
            return f'{self.brand} {self.name} - очистка лотков не требуется.'

    def get_info(self):
        cappuccino_status = 'есть' if self.has_cappuccinator else 'нет'
        status = f"""
Название: {self.name}
Бренд: {self.brand}
Год выпуска: {self.year}
Капучинатор: {cappuccino_status}
Доступные виды кофе: {", ".join(self.coffee_types)}
Статус: {'требуется очистка' if self.need_cleaning else 'готова к работе'}
"""
        return status

premium_machine = CoffeeMachine(
    name='CoffeeMaster 5000',
    brand='DeLonghi',
    has_cappuccinator=True,
    year=2023,
    coffee_types=["эспрессо", "американо", "капучино", "латте", "макиато"]
)
basic_machine = CoffeeMachine(
    name="SimpleBrew",
    brand="Philips",
    has_cappuccinator=False,
    year=2021,
    coffee_types=["эспрессо", "американо"]
)

if __name__ == '__main__':
    # методы для обеих кофе-машин
    print("--- Тестирование кофе-машин ---\n")

    print("--- Премиум кофе-машина ---")
    print(premium_machine.get_info())

    # приготовление кофе
    print(premium_machine.make_coffee("капучино"))
    print(premium_machine.make_coffee("эспрессо"))
    print(premium_machine.make_coffee("раф"))  #не доступен

    # После приготовления кофе проверяем статус и делаем очистку
    print("\nПосле приготовления кофе:")
    print(premium_machine.start_cleaning())
    print(premium_machine.clean_trays())

    print("\n" + "=" * 50 + "\n")

    print("--- Базовая кофе-машина ---")
    print(basic_machine.get_info())

    print(basic_machine.make_coffee("американо"))
    print(basic_machine.make_coffee("капучино"))  # нет капучинатора

    print(basic_machine.start_cleaning())
    print(basic_machine.clean_filter())

    print("\n" + "=" * 50 + "\n")

    # Демонстрация изменения состояния
    print("--- Работа методов ---")
    print("Сначала готовим кофе на премиум машине:")
    print(premium_machine.make_coffee("латте"))
    print(f"Нужна ли очистка? {premium_machine.need_cleaning}")
    print("Запускаем очистку:")
    print(premium_machine.start_cleaning())
    print(f"Нужна ли очистка теперь? {premium_machine.need_cleaning}")