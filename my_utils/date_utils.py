"""Функции для работы с датами"""
from datetime import datetime, timedelta

def get_current_date():
    """Возвращает текущую дату в формате ГГГГ-ММ-ДД"""
    return datetime.now().strftime("%Y-%m-%d")

def days_between_dates(date1, date2):
    """Возвращает количество дней между двумя датами (date1, date2 в формате 'YYYY-MM-DD')"""
    d1 = datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.strptime(date2, "%Y-%m-%d")
    return abs((d2 - d1).days)

def is_weekend(date_str):
    """Проверяет, является ли дата выходным днем"""
    date = datetime.strptime(date_str, "%Y-%m-%d")
    return date.weekday() >= 5  # 5=суббота, 6=воскресенье

def add_days(date_str, days):
    """Добавляет указанное количество дней к дате"""
    date = datetime.strptime(date_str, "%Y-%m-%d")
    new_date = date + timedelta(days=days)
    return new_date.strftime("%Y-%m-%d")