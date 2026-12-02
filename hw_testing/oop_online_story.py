from abc import ABC, abstractmethod  # Для создания абстрактных классов
from dataclasses import dataclass  # Убирает лишний код в классах с данными


@dataclass  # Декоратор сам создает init для класса
class Product:
  name: str  # Название товара
  price: float  # Цена товара


class Cart:

  def init(self):
    self.items: list[Product] = []  # Список товаров в корзине

  def iadd(self, product: Product):  # Позволяет добавлять товар через +=
    self.items.append(product)  # Кладем товар в список
    return self  # Возвращаем саму корзину

  def isub(self, product: Product):  # Позволяет удалять товар через -=
    if product in self.items:  # Проверяем, есть ли товар в корзине
      self.items.remove(product)  # Убираем его из списка
    return self  # Возвращаем корзину

  @property  # Позволяет вызывать метод как переменную (без скобок)
  def subtotal(self) -> float:
    return sum(p.price for p in self.items)  # Считаем сумму цен всех товаров


class Discount(ABC):  # Базовый класс для всех скидок

  @abstractmethod  # Заставляет наследников обязательно написать этот метод
  def apply(self, total: float) -> float:
    pass


@dataclass
class PercentageDiscount(Discount):  # Скидка в процентах (наследуем Discount)
  percent: float  # Размер скидки в %

  def apply(self, total: float) -> float:
    return total * (1 - self.percent / 100)  # Вычитаем процент из суммы


@dataclass
class FixedDiscount(Discount):  # Фиксированная скидка (наследуем Discount)
  amount: float  # Сумма скидки в рублях

  def apply(self, total: float) -> float:
    return max(0.0, total - self.amount)  # Вычитаем скидку, но не уходим в минус


class PriceFormatter:  # Класс для красивого вывода цены

  @staticmethod  # Метод не привязан к объекту, вызывается напрямую от класса
  def fmt(amount: float) -> str:
    return f"{amount:,.2f} ₽"  # Форматируем число с пробелами и знаком рубля


@dataclass
class Checkout:  # Итоговый расчет заказа (связывает корзину и скидку)
  cart: Cart  # Передаем корзину
  discount: Discount = None  # Передаем скидку (по умолчанию её нет)

  @property
  def total(self) -> float:
    res = self.cart.subtotal  # Берем сумму без скидки
    return (
        self.discount.apply(res) if self.discount else res
    )  # Применяем скидку, если она есть


# Проверка работы
if 'name' == "main":  # Точка входа в программу
  cart = Cart()  # Создаем пустую корзину
  cart += Product("Ноутбук", 75000.0)  # Добавляем ноутбук через +=
  cart += Product("Мышка", 2500.0)  # Добавляем мышку через +=

  discount = PercentageDiscount(10)  # Создаем скидку на 10%
  order = Checkout(cart, discount)  # Оформляем заказ с корзиной и скидкой

  print("Без скидки:", PriceFormatter.fmt(cart.subtotal))  # Выводим сумму до скидки
  print("Итого:", PriceFormatter.fmt(order.total))  # Выводим финальную сумму