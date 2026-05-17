"""
Модуль реализации дека на Python
Двусвязный список
"""


class DequeNode:
    """Узел двусвязного списка"""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Deque:
    """Дек на основе двусвязного списка"""
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def is_empty(self):
        """Проверка на пустоту"""
        return self.head is None
    
    def push_front(self, value):
        """Добавить элемент в начало"""
        new_node = DequeNode(value)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        self.size += 1
        return True
    
    def push_back(self, value):
        """Добавить элемент в конец"""
        new_node = DequeNode(value)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self.size += 1
        return True
    
    def pop_front(self):
        """Удалить элемент из начала"""
        if self.is_empty():
            raise IndexError("Дек пуст! Невозможно удалить элемент из начала.")
        
        value = self.head.data
        
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        
        self.size -= 1
        return value
    
    def pop_back(self):
        """Удалить элемент из конца"""
        if self.is_empty():
            raise IndexError("Дек пуст! Невозможно удалить элемент из конца.")
        
        value = self.tail.data
        
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        
        self.size -= 1
        return value
    
    def get_all(self):
        """Получить все элементы в виде списка"""
        elements = []
        current = self.head
        
        while current is not None:
            elements.append(current.data)
            current = current.next
        
        return elements
    
    def clear(self):
        """Очистить дек"""
        self.head = None
        self.tail = None
        self.size = 0
    
    def get_size(self):
        """Получить размер дека"""
        return self.size


# ========================================
# ГЛОБАЛЬНЫЙ ЭКЗЕМПЛЯР
# ========================================
_deque = None


# ========================================
# API ФУНКЦИИ ДЛЯ ВНЕШНЕГО ИСПОЛЬЗОВАНИЯ
# ========================================

def init_deque():
    """Инициализация дека"""
    global _deque
    _deque = Deque()
    print("✅ Python deque инициализирован")
    return True


def push_front(value):
    """Добавить в начало"""
    global _deque
    if _deque is None:
        raise RuntimeError("Дек не инициализирован! Вызовите init_deque()")
    return _deque.push_front(int(value))


def push_back(value):
    """Добавить в конец"""
    global _deque
    if _deque is None:
        raise RuntimeError("Дек не инициализирован! Вызовите init_deque()")
    return _deque.push_back(int(value))


def pop_front():
    """Удалить из начала"""
    global _deque
    if _deque is None:
        raise RuntimeError("Дек не инициализирован! Вызовите init_deque()")
    return _deque.pop_front()


def pop_back():
    """Удалить из конца"""
    global _deque
    if _deque is None:
        raise RuntimeError("Дек не инициализирован! Вызовите init_deque()")
    return _deque.pop_back()


def get_all():
    """Получить все элементы"""
    global _deque
    if _deque is None:
        return []
    return _deque.get_all()


def is_empty():
    """Проверка на пустоту"""
    global _deque
    if _deque is None:
        return True
    return _deque.is_empty()


def get_size():
    """Получить размер"""
    global _deque
    if _deque is None:
        return 0
    return _deque.get_size()


def clear():
    """Очистить дек"""
    global _deque
    if _deque is None:
        return True
    _deque.clear()
    return True


# Тестирование при запуске модуля напрямую
if __name__ == "__main__":
    print("=== Тест модуля deque_python ===")
    init_deque()
    push_front(10)
    push_back(20)
    push_front(5)
    print(f"Элементы: {get_all()}")
    print(f"Размер: {get_size()}")
    print(f"Удалён из начала: {pop_front()}")
    print(f"Элементы: {get_all()}")
    clear()
    print(f"После очистки: {get_all()}")
    print("✅ Тест пройден!")