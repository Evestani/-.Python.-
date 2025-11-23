import pytest


@pytest.fixture()
def set_up():
    """Создание фикстуры для отдельного теста."""
    print("Start test")   # перед тестом
    yield  # сам тест
    print("Finish test")  # после теста

@pytest.fixture(scope="module")
def set_group():
    """Создание фикстуры для всей тестовой сессии."""
    print("Enter system")  # перед тестовой сессией
    yield  # сама тестовая сессия
    print("Exit system")  # после тестовой сессии
