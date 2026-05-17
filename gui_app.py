"""
Графическое приложение для работы с деком
Поддержка трёх реализаций: Python, C++ (динамическая память), C++ (STL)
"""

import tkinter as tk
from tkinter import messagebox
import ctypes
import os
import sys
import importlib


class DequeWrapper:
    """Обёртка для работы с различными реализациями дека"""
    
    def __init__(self, implementation='python'):
        self.implementation = implementation
        self.lib = None
        self.module = None
        
        if implementation == 'python':
            self.load_python_module()
        else:
            self.load_cpp_library(implementation)
    
    def load_python_module(self):
        """Загрузка Python модуля"""
        try:
            # Перезагружаем модуль, чтобы избежать кэширования
            if 'deque_python' in sys.modules:
                importlib.reload(sys.modules['deque_python'])
                self.module = sys.modules['deque_python']
            else:
                import deque_python
                self.module = deque_python
            
            # Проверяем наличие всех необходимых функций
            required_functions = ['init_deque', 'push_front', 'push_back', 
                                'pop_front', 'pop_back', 'get_all', 
                                'is_empty', 'get_size', 'clear']
            
            for func_name in required_functions:
                if not hasattr(self.module, func_name):
                    raise AttributeError(f"Функция '{func_name}' не найдена в модуле deque_python")
            
            print("✅ Python модуль загружен успешно")
            print(f"   Доступные функции: {dir(self.module)}")
            
        except ImportError as e:
            raise Exception(f"Не удалось импортировать deque_python.py:\n{e}\n\n"
                          f"Убедитесь, что файл deque_python.py находится в той же папке!")
        except AttributeError as e:
            raise Exception(f"Ошибка в модуле deque_python.py:\n{e}\n\n"
                          f"Проверьте, что все функции определены правильно!")
    
    def load_cpp_library(self, impl_type):
        """Загрузка C++ библиотеки"""
        try:
            # Определяем имя библиотеки
            if sys.platform.startswith('win'):
                lib_name = f'deque_{impl_type}.dll'
            else:
                lib_name = f'deque_{impl_type}.so'
            
            # Ищем библиотеку
            current_dir = os.path.dirname(os.path.abspath(__file__))
            lib_path = os.path.join(current_dir, lib_name)
            
            if not os.path.exists(lib_path):
                lib_path = lib_name
            
            print(f"Попытка загрузить: {lib_path}")
            
            # Загружаем библиотеку
            self.lib = ctypes.CDLL(lib_path)
            
            # Определение типов функций
            self.lib.init_deque.argtypes = []
            self.lib.init_deque.restype = None
            
            self.lib.push_front.argtypes = [ctypes.c_int]
            self.lib.push_front.restype = None
            
            self.lib.push_back.argtypes = [ctypes.c_int]
            self.lib.push_back.restype = None
            
            self.lib.pop_front.argtypes = []
            self.lib.pop_front.restype = ctypes.c_int
            
            self.lib.pop_back.argtypes = []
            self.lib.pop_back.restype = ctypes.c_int
            
            self.lib.is_empty.argtypes = []
            self.lib.is_empty.restype = ctypes.c_int
            
            self.lib.get_size.argtypes = []
            self.lib.get_size.restype = ctypes.c_int
            
            self.lib.get_all.argtypes = [ctypes.POINTER(ctypes.c_int), 
                                         ctypes.POINTER(ctypes.c_int)]
            self.lib.get_all.restype = None
            
            self.lib.clear_deque.argtypes = []
            self.lib.clear_deque.restype = None
            
            print(f"✅ Библиотека {lib_name} успешно загружена!")
            
        except OSError as e:
            error_msg = (
                f"Не удалось загрузить библиотеку {lib_name}!\n\n"
                f"Возможные причины:\n"
                f"1. Файл не скомпилирован или отсутствует\n"
                f"2. Не хватает зависимостей компилятора\n"
                f"3. Ошибка при компиляции\n\n"
                f"Скомпилируйте библиотеку командой:\n"
                f"g++ -shared -o {lib_name} deque_cpp_{impl_type}.cpp -static-libgcc -static-libstdc++\n\n"
                f"Или используйте Python реализацию."
            )
            raise Exception(error_msg)
    
    def init_deque(self):
        """Инициализация дека"""
        if self.implementation == 'python':
            self.module.init_deque()
        else:
            self.lib.init_deque()
    
    def push_front(self, value):
        """Добавить в начало"""
        if self.implementation == 'python':
            self.module.push_front(value)
        else:
            self.lib.push_front(ctypes.c_int(value))
    
    def push_back(self, value):
        """Добавить в конец"""
        if self.implementation == 'python':
            self.module.push_back(value)
        else:
            self.lib.push_back(ctypes.c_int(value))
    
    def pop_front(self):
        """Удалить из начала"""
        if self.implementation == 'python':
            return self.module.pop_front()
        else:
            result = self.lib.pop_front()
            if result == -999999:
                raise IndexError("Дек пуст!")
            return result
    
    def pop_back(self):
        """Удалить из конца"""
        if self.implementation == 'python':
            return self.module.pop_back()
        else:
            result = self.lib.pop_back()
            if result == -999999:
                raise IndexError("Дек пуст!")
            return result
    
    def is_empty(self):
        """Проверка на пустоту"""
        if self.implementation == 'python':
            return self.module.is_empty()
        else:
            return self.lib.is_empty() == 1
    
    def get_size(self):
        """Получить размер"""
        if self.implementation == 'python':
            return self.module.get_size()
        else:
            return self.lib.get_size()
    
    def get_all(self):
        """Получить все элементы"""
        if self.implementation == 'python':
            return self.module.get_all()
        else:
            buffer = (ctypes.c_int * 1000)()
            count = ctypes.c_int(0)
            self.lib.get_all(buffer, ctypes.byref(count))
            return [buffer[i] for i in range(count.value)]
    
    def clear(self):
        """Очистить дек"""
        if self.implementation == 'python':
            self.module.clear()
        else:
            self.lib.clear_deque()


class DequeGUI:
    """Графический интерфейс для работы с деком"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔄 Управление Деком - Лабораторная работа")
        self.root.geometry("950x750")
        self.root.resizable(False, False)
        
        # Текущая реализация
        self.current_implementation = 'python'
        self.deque = None
        self.initialized = False
        
        # Цвета
        self.colors = {
            'bg': '#f0f0f0',
            'frame': '#ffffff',
            'button': '#4CAF50',
            'delete_btn': '#f44336',
            'node': '#2196F3',
            'node_border': '#1976D2',
            'python': '#3776AB',
            'cpp': '#00599C',
            'stl': '#659AD2'
        }
        
        # Инициализируем Python версию
        self.init_wrapper()
        
        self.setup_ui()
        self.update_visualization()
    
    def init_wrapper(self):
        """Инициализация обёртки дека"""
        try:
            self.deque = DequeWrapper(self.current_implementation)
            print(f"✅ Wrapper создан для: {self.current_implementation}")
        except Exception as e:
            messagebox.showerror("❌ Критическая ошибка", 
                               f"Не удалось загрузить модуль!\n\n{e}")
            print(f"❌ Ошибка: {e}")
            self.root.destroy()
    
    def setup_ui(self):
        """Создание интерфейса"""
        self.root.configure(bg=self.colors['bg'])
        
        # Заголовок
        title_frame = tk.Frame(self.root, bg=self.colors['frame'], relief=tk.RAISED, bd=2)
        title_frame.pack(fill=tk.X, padx=10, pady=10)
        
        title = tk.Label(title_frame, text="🔄 УПРАВЛЕНИЕ ДЕКОМ 🔄", 
                        font=('Arial', 20, 'bold'), bg=self.colors['frame'], fg='#333')
        title.pack(pady=10)
        
        subtitle = tk.Label(title_frame, text="Лабораторная работа: Структуры данных", 
                           font=('Arial', 11, 'italic'), bg=self.colors['frame'], fg='#666')
        subtitle.pack(pady=(0, 10))
        
        # Выбор реализации
        impl_frame = tk.LabelFrame(self.root, text="⚙️ Выбор реализации дека", 
                                   font=('Arial', 12, 'bold'), bg=self.colors['bg'],
                                   fg='#333', relief=tk.GROOVE, bd=2)
        impl_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.impl_var = tk.StringVar(value='python')
        
        radio_container = tk.Frame(impl_frame, bg=self.colors['bg'])
        radio_container.pack(pady=10)
        
        implementations = [
            ('🐍 Python (двусвязный список)', 'python', self.colors['python']),
            ('⚡ C++ (динамическая память)', 'dynamic', self.colors['cpp']),
            ('📚 C++ STL (std::deque)', 'stl', self.colors['stl'])
        ]
        
        for text, value, color in implementations:
            frame = tk.Frame(radio_container, bg=self.colors['bg'])
            frame.pack(side=tk.LEFT, padx=15, pady=5)
            
            rb = tk.Radiobutton(frame, text=text, variable=self.impl_var, 
                              value=value, font=('Arial', 11, 'bold'), 
                              bg=self.colors['bg'], fg=color,
                              selectcolor='#e0e0e0',
                              command=self.change_implementation,
                              cursor='hand2')
            rb.pack(anchor=tk.W)
        
        # Статус
        status_frame = tk.Frame(self.root, bg=self.colors['bg'])
        status_frame.pack(pady=5)
        
        self.status_label = tk.Label(status_frame, text="⚠️ Статус: НЕ ИНИЦИАЛИЗИРОВАН", 
                                     font=('Arial', 13, 'bold'), fg='#C62828', 
                                     bg=self.colors['bg'])
        self.status_label.pack()
        
        # Панель управления
        control_frame = tk.LabelFrame(self.root, text="🎮 Операции с деком", 
                                     font=('Arial', 12, 'bold'), bg=self.colors['bg'],
                                     fg='#333', relief=tk.GROOVE, bd=2)
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Кнопка инициализации
        init_btn = tk.Button(control_frame, text="🔧 Инициализировать дек", 
                           command=self.initialize_deque,
                           font=('Arial', 12, 'bold'), bg='#FF9800', fg='white',
                           relief=tk.RAISED, bd=3, padx=20, pady=8, cursor='hand2')
        init_btn.pack(pady=10)
        
        # Добавление элементов
        add_frame = tk.LabelFrame(control_frame, text="➕ Добавление элементов",
                                 font=('Arial', 11, 'bold'), bg=self.colors['bg'],
                                 fg='#2E7D32')
        add_frame.pack(pady=10, padx=20, fill=tk.X)
        
        add_inner = tk.Frame(add_frame, bg=self.colors['bg'])
        add_inner.pack(pady=10)
        
        tk.Label(add_inner, text="Введите число:", font=('Arial', 11, 'bold'), 
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        
        self.value_entry = tk.Entry(add_inner, font=('Arial', 13), width=12, 
                                   relief=tk.SOLID, bd=2, justify='center')
        self.value_entry.pack(side=tk.LEFT, padx=10)
        self.value_entry.bind('<Return>', lambda e: self.push_front())
        
        tk.Button(add_inner, text="⬅️ Добавить в начало", command=self.push_front,
                 font=('Arial', 11, 'bold'), bg='#4CAF50', fg='white',
                 relief=tk.RAISED, bd=3, padx=15, pady=6, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(add_inner, text="Добавить в конец ➡️", command=self.push_back,
                 font=('Arial', 11, 'bold'), bg='#4CAF50', fg='white',
                 relief=tk.RAISED, bd=3, padx=15, pady=6, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Удаление элементов
        delete_frame = tk.LabelFrame(control_frame, text="➖ Удаление элементов",
                                    font=('Arial', 11, 'bold'), bg=self.colors['bg'],
                                    fg='#C62828')
        delete_frame.pack(pady=10, padx=20, fill=tk.X)
        
        delete_inner = tk.Frame(delete_frame, bg=self.colors['bg'])
        delete_inner.pack(pady=10)
        
        tk.Button(delete_inner, text="❌ Удалить из начала", command=self.pop_front,
                 font=('Arial', 11, 'bold'), bg='#f44336', fg='white',
                 relief=tk.RAISED, bd=3, padx=15, pady=6, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        tk.Button(delete_inner, text="❌ Удалить из конца", command=self.pop_back,
                 font=('Arial', 11, 'bold'), bg='#f44336', fg='white',
                 relief=tk.RAISED, bd=3, padx=15, pady=6, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        tk.Button(delete_inner, text="🗑️ Очистить дек", command=self.clear_deque,
                 font=('Arial', 11, 'bold'), bg='#9E9E9E', fg='white',
                 relief=tk.RAISED, bd=3, padx=15, pady=6, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        # Информация
        info_frame = tk.Frame(self.root, bg=self.colors['frame'], relief=tk.RAISED, bd=2)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        info_inner = tk.Frame(info_frame, bg=self.colors['frame'])
        info_inner.pack(pady=8)
        
        self.size_label = tk.Label(info_inner, text="📊 Размер: 0", 
                                  font=('Arial', 12, 'bold'), bg=self.colors['frame'],
                                  fg='#1976D2')
        self.size_label.pack(side=tk.LEFT, padx=30)
        
        tk.Label(info_inner, text="|", font=('Arial', 12, 'bold'),
                bg=self.colors['frame'], fg='#999').pack(side=tk.LEFT, padx=10)
        
        self.impl_label = tk.Label(info_inner, text="💻 Реализация: 🐍 Python", 
                                  font=('Arial', 12, 'bold'), bg=self.colors['frame'],
                                  fg='#388E3C')
        self.impl_label.pack(side=tk.LEFT, padx=30)
        
        # Холст для визуализации
        viz_frame = tk.LabelFrame(self.root, text="📺 Визуализация структуры дека", 
                                 font=('Arial', 12, 'bold'), bg=self.colors['bg'],
                                 fg='#333', relief=tk.GROOVE, bd=2)
        viz_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(viz_frame, bg='white', height=300, relief=tk.SUNKEN, bd=2)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def change_implementation(self):
        """Смена реализации"""
        new_impl = self.impl_var.get()
        
        if self.initialized:
            result = messagebox.askyesno("⚠️ Внимание!", 
                                         "Смена реализации приведёт к очистке всех данных!\n\n"
                                         "Продолжить?")
            if not result:
                self.impl_var.set(self.current_implementation)
                return
        
        try:
            self.deque = DequeWrapper(new_impl)
            self.current_implementation = new_impl
            self.initialized = False
            self.update_status()
            self.update_impl_label()
            self.update_visualization()
            
            if not self.initialized:
                messagebox.showinfo("✅ Готово", 
                                  f"Реализация изменена на:\n{self.get_impl_name()}\n\n"
                                  f"Нажмите 'Инициализировать дек' для начала работы.")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", str(e))
            self.impl_var.set(self.current_implementation)
            try:
                self.deque = DequeWrapper(self.current_implementation)
            except:
                pass
    
    def get_impl_name(self):
        """Получить название реализации"""
        names = {
            'python': '🐍 Python',
            'dynamic': '⚡ C++ (динамическая память)',
            'stl': '📚 C++ STL'
        }
        return names.get(self.current_implementation, 'Unknown')
    
    def update_impl_label(self):
        """Обновить метку реализации"""
        self.impl_label.config(text=f"💻 Реализация: {self.get_impl_name()}")
    
    def initialize_deque(self):
        """Инициализация дека"""
        try:
            self.deque.init_deque()
            self.initialized = True
            self.update_status()
            self.update_visualization()
            messagebox.showinfo("✅ Успех!", 
                              f"Дек инициализирован!\n\n{self.get_impl_name()}")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"Ошибка инициализации:\n\n{e}")
    
    def update_status(self):
        """Обновление статуса"""
        if self.initialized:
            self.status_label.config(text="✅ Статус: ГОТОВ К РАБОТЕ", fg='#2E7D32')
        else:
            self.status_label.config(text="⚠️ Статус: НЕ ИНИЦИАЛИЗИРОВАН", fg='#C62828')
    
    def check_initialized(self):
        """Проверка инициализации"""
        if not self.initialized:
            messagebox.showwarning("⚠️ Предупреждение", 
                                 "Дек не инициализирован!\n\nНажмите 'Инициализировать дек'")
            return False
        return True
    
    def push_front(self):
        """Добавить в начало"""
        if not self.check_initialized():
            return
        try:
            value_str = self.value_entry.get().strip()
            if not value_str:
                messagebox.showwarning("⚠️ Пустое поле", "Введите число!")
                return
            value = int(value_str)
            self.deque.push_front(value)
            self.value_entry.delete(0, tk.END)
            self.update_visualization()
        except ValueError:
            messagebox.showerror("❌ Ошибка", "Введите целое число!")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"{e}")
    
    def push_back(self):
        """Добавить в конец"""
        if not self.check_initialized():
            return
        try:
            value_str = self.value_entry.get().strip()
            if not value_str:
                messagebox.showwarning("⚠️ Пустое поле", "Введите число!")
                return
            value = int(value_str)
            self.deque.push_back(value)
            self.value_entry.delete(0, tk.END)
            self.update_visualization()
        except ValueError:
            messagebox.showerror("❌ Ошибка", "Введите целое число!")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"{e}")
    
    def pop_front(self):
        """Удалить из начала"""
        if not self.check_initialized():
            return
        try:
            value = self.deque.pop_front()
            self.update_visualization()
            messagebox.showinfo("✅ Удалено", f"Удалён элемент из начала:\n{value}")
        except IndexError:
            messagebox.showwarning("⚠️ Дек пуст!", "Невозможно удалить элемент!")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"{e}")
    
    def pop_back(self):
        """Удалить из конца"""
        if not self.check_initialized():
            return
        try:
            value = self.deque.pop_back()
            self.update_visualization()
            messagebox.showinfo("✅ Удалено", f"Удалён элемент из конца:\n{value}")
        except IndexError:
            messagebox.showwarning("⚠️ Дек пуст!", "Невозможно удалить элемент!")
        except Exception as e:
            messagebox.showerror("❌ Ошибка", f"{e}")
    
    def clear_deque(self):
        """Очистить дек"""
        if not self.check_initialized():
            return
        if self.deque.is_empty():
            messagebox.showinfo("ℹ️ Информация", "Дек уже пуст!")
            return
        result = messagebox.askyesno("⚠️ Подтверждение", 
                                     "Удалить ВСЕ элементы?")
        if result:
            try:
                self.deque.clear()
                self.update_visualization()
                messagebox.showinfo("✅ Готово", "Дек очищен!")
            except Exception as e:
                messagebox.showerror("❌ Ошибка", f"{e}")
    
    def update_visualization(self):
        """Обновление визуализации"""
        self.canvas.delete('all')
        
        if not self.initialized:
            self.canvas.create_text(475, 150, text="⚠️ Дек не инициализирован", 
                                   font=('Arial', 18, 'italic'), fill='#999')
            self.size_label.config(text="📊 Размер: -")
            return
        
        try:
            elements = self.deque.get_all()
            size = self.deque.get_size()
            self.size_label.config(text=f"📊 Размер: {size}")
            
            if not elements:
                self.canvas.create_text(475, 150, text="📭 Дек пуст", 
                                       font=('Arial', 18, 'bold'), fill='#999')
                return
            
            # Параметры отрисовки
            node_width = 70
            node_height = 50
            spacing = 30
            start_x = 50
            y = 125
            
            # Метка HEAD
            self.canvas.create_text(start_x + node_width // 2, y - 40, 
                                   text="HEAD ⬇", font=('Arial', 12, 'bold'), fill='#1976D2')
            
            # Отрисовка узлов
            for i, value in enumerate(elements):
                x = start_x + i * (node_width + spacing)
                
                # Цвет узла
                if i == 0:
                    node_color = '#1976D2'
                elif i == len(elements) - 1:
                    node_color = '#388E3C'
                else:
                    node_color = '#2196F3'
                
                # Узел
                self.canvas.create_rectangle(x, y, x + node_width, y + node_height,
                                            fill=node_color, outline='#1976D2', width=3)
                self.canvas.create_text(x + node_width // 2, y + node_height // 2,
                                       text=str(value), font=('Arial', 14, 'bold'), fill='white')
                
                # Стрелки
                if i < len(elements) - 1:
                    arrow_start_x = x + node_width
                    arrow_end_x = x + node_width + spacing
                    arrow_y = y + node_height // 2
                    
                    self.canvas.create_line(arrow_start_x, arrow_y - 8, arrow_end_x, arrow_y - 8,
                                          arrow=tk.LAST, fill='#4CAF50', width=2)
                    self.canvas.create_text(arrow_start_x + spacing // 2, arrow_y - 18,
                                          text="next", font=('Arial', 8), fill='#4CAF50')
                    
                    self.canvas.create_line(arrow_end_x, arrow_y + 8, arrow_start_x, arrow_y + 8,
                                          arrow=tk.LAST, fill='#FF5722', width=2)
                    self.canvas.create_text(arrow_start_x + spacing // 2, arrow_y + 18,
                                          text="prev", font=('Arial', 8), fill='#FF5722')
            
            # Метка TAIL
            last_x = start_x + (len(elements) - 1) * (node_width + spacing)
            self.canvas.create_text(last_x + node_width // 2, y + node_height + 30, 
                                   text="⬆ TAIL", font=('Arial', 12, 'bold'), fill='#388E3C')
            
        except Exception as e:
            print(f"Ошибка визуализации: {e}")


def main():
    """Главная функция"""
    root = tk.Tk()
    app = DequeGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()