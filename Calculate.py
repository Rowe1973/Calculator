import tkinter as tk
from tkinter import ttk
import math
import requests
import os
from playsound import playsound
import threading

class Calculator:
    def __init__(self, root):
        # Сохранение ссылки на главное окно приложения
        self.root = root
        # Установка заголовка окна
        self.root.title("Калькулятор")
        # Установка цвета фона окна в темно-серый
        self.root.configure(bg='#2c3e50')
        # Запрет изменения размера окна пользователем
        self.root.resizable(False, False)
        
        # Создание и настройка стиля для кнопок
        style = ttk.Style()
        # Использование альтернативной темы оформления
        style.theme_use('alt')
        # Настройка шрифта и отступов для всех кнопок
        style.configure('TButton', font=("Arial", 18), padding=10)
        # Настройка изменения цвета при наведении курсора
        style.map('TButton',
                  background=[('active', '#3498db')],  # Цвет фона при наведении
                  foreground=[('active', 'white')])  # Цвет текста при наведении
        
        # Создание поля ввода для отображения выражений и результатов
        self.entry = tk.Entry(root, width=16, font=("Arial", 24), borderwidth=2, relief="solid",
                             bg='#ecf0f1', fg='black', justify='right')
        # Размещение поля ввода в сетке (строка 0, столбец 0, занимает 5 столбцов)
        self.entry.grid(row=0, column=0, columnspan=5, padx=5, pady=5, ipady=8)
        
        # Привязка клавиши Enter к функции вычисления результата
        self.root.bind('<Return>', lambda event: self.calculate())
        
        # Определение текста для всех кнопок калькулятора
        buttons = [
            '7', '8', '9', '/', '√',
            '4', '5', '6', '*', '%',
            '1', '2', '3', '-', 'C',
            '(', '0', '.', '=', ')'
        ]
        
        # Начальные координаты для размещения кнопок в сетке
        row = 1
        col = 0
        # Словарь для хранения ссылок на все созданные кнопки
        self.buttons_ref = {}
        
        # Создание и размещение каждой кнопки из списка
        for button in buttons:
            # Определение действия при нажатии кнопки (вызов метода click)
            action = lambda x=button: self.click(x)
            
            # Настройка кнопки "C" (очистка) - красная
            if button == 'C':
                btn = tk.Button(root, text=button, width=5, height=2, font=("Arial", 18),
                                bg='#e74c3c', fg='white', activebackground='#7f0000', activeforeground='white',
                                relief='raised', bd=2, command=action)
                # Изменение цвета фона при наведении курсора
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#7f0000'))
                # Возврат исходного цвета при уходе курсора
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg='#e74c3c'))
            # Настройка кнопки "=" (равно) - оранжевая
            elif button == '=':
                btn = tk.Button(root, text=button, width=5, height=2, font=("Arial", 18),
                                bg='#e67e22', fg='white', activebackground='#d35400', activeforeground='white',
                                relief='raised', bd=2, command=self.calculate)
                # Изменение цвета фона при наведении курсора
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#d35400'))
                # Возврат исходного цвета при уходе курсора
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg='#e67e22'))
            # Настройка всех остальных кнопок - темно-серые
            else:
                btn = tk.Button(root, text=button, width=5, height=2, font=("Arial", 18),
                                bg='#34495e', fg='white', activebackground='#3498db', activeforeground='white',
                                relief='raised', bd=2, command=action)
                # Светлеет при наведении
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#2980b9'))
                # Возврат к исходному цвету при уходе курсора
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg='#34495e'))
            
            # Размещение кнопки в сетке
            btn.grid(row=row, column=col, padx=5, pady=5)
            # Сохранение ссылки на кнопку в словарь
            self.buttons_ref[button] = btn
            
            # Переход к следующему столбцу
            col += 1
            # Перенос на новую строку при достижении 5 столбцов
            if (row == 1 and col > 4) or (row == 2 and col > 4) or (row == 3 and col > 4):
                col = 0  # Возврат к первому столбцу
                row += 1  # Переход к следующей строке
        
        # Корректировка позиции кнопки "0" на четвертой строке, втором столбце
        zero_btn = self.buttons_ref['0']
        zero_btn.grid(row=4, column=1, padx=5, pady=5)
        
        # Размещение кнопки "(" (левая скобка) на четвертой строке, первом столбце
        self.buttons_ref['('].grid(row=4, column=0, padx=5, pady=5)
        # Размещение кнопки ")" (правая скобка) на четвертой строке, пятом столбце
        self.buttons_ref[')'].grid(row=4, column=4, padx=5, pady=5)

    def click(self, key):
        # Запуск воспроизведения звукового файла в отдельном потоке, чтобы не блокировать интерфейс
        threading.Thread(target=playsound, args=("button.wav",), daemon=True).start()
        
        # Обработка нажатия кнопки "C" - очистка поля ввода
        if key == "C":
            self.entry.delete(0, tk.END)
        # Обработка нажатия кнопки "√" - вычисление квадратного корня
        elif key == "√":
            try:
                # Получение текущего значения из поля ввода
                value = float(self.entry.get())
                # Вычисление квадратного корня
                result = math.sqrt(value)
                # Очистка поля и вставка результата
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except:
                # Обработка ошибки (невозможно преобразовать в число)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Ошибка")
        # Обработка нажатия кнопки "%" - вычисление процента
        elif key == "%":
            try:
                # Получение текущего значения из поля ввода
                value = float(self.entry.get())
                # Вычисление процента (деление на 100)
                result = value / 100
                # Очистка поля и вставка результата
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except:
                # Обработка ошибки (невозможно преобразовать в число)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Ошибка")
        # Обработка нажатия кнопки "." - добавление десятичной точки
        elif key == ".":
            # Получение текущего содержимого поля
            current = self.entry.get()
            # Проверка, что точка еще не добавлена
            if "." not in current:
                # Добавление точки в конец
                self.entry.insert(tk.END, ".")
        # Обработка нажатия всех остальных кнопок (цифры и операторы)
        else:
            # Добавление символа в конец поля ввода
            self.entry.insert(tk.END, key)

    def calculate(self):
        # Попытка вычисления выражения в поле ввода
        try:
            # Вычисление результата с помощью функции eval
            result = eval(self.entry.get())
            # Очистка поля и вставка результата
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
        except:
            # Обработка ошибки вычисления (синтаксическая ошибка и др.)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Ошибка")

# Запуск приложения только при непосредственном запуске этого файла
if __name__ == "__main__":
    # Создание главного окна Tkinter
    root = tk.Tk()
    # Установка иконки окна из файла calculator.ico
    root.iconbitmap("calculator.ico")
    # Создание экземпляра калькулятора и передача ему главного окна
    calc = Calculator(root)
    # Запуск основного цикла обработки событий Tkinter
    root.mainloop()