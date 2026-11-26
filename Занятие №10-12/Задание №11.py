import json
import tkinter as tk
from tkinter import messagebox

import requests

FIELDS = ['company', 'created_at', 'email', 'id', 'name', 'url']


def get_data():
    text = entry.get().strip()
    if not text:
        messagebox.showwarning('Внимание', 'Введите имя репозитория')
        return

    username = text.split('/')[0]
    url = f'https://api.github.com/users/{username}'

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as e:
        messagebox.showerror('Ошибка', f'Не удалось выполнить запрос:\n{e}')
        return

    if response.status_code != 200:
        messagebox.showerror('Ошибка',
                             f'GitHub вернул код {response.status_code}.\n'
                             f'Проверьте имя пользователя.')
        return

    user_data = response.json()

    result = {}
    for key in FIELDS:
        result[key] = user_data.get(key)

    filename = f'{username}_data.json'
    with open(filename, 'w', encoding='utf-8') as write_file:
        json.dump(result, write_file, indent=4, ensure_ascii=False)

    output.delete('1.0', tk.END)
    output.insert(tk.END, json.dumps(result, indent=4, ensure_ascii=False))
    output.insert(tk.END, f'\n\nДанные сохранены в файл {filename}')


# ---------- графический интерфейс ----------
import tkinter as tk
from tkinter import ttk

# ----------- графический интерфейс -----------
root = tk.Tk()
root.title('GitHub: данные пользователя')
root.geometry('540x440')
root.configure(bg="#008F88")  # Мягкий светло-серый фон окна
root.resizable(False, False)  # Запрет случайного растягивания окна

# Настройка стилей ttk
style = ttk.Style()
style.theme_use('clam')  # Более современная базовая тема вместо устаревшей стандартной

style.configure('TFrame', background="#9bbef3")
style.configure('TLabel', background="#88a7d4", foreground='#1f2328', font=('Segoe UI', 10, 'bold'))
style.configure('TEntry', padding=6, font=('Segoe UI', 10))
style.configure('Accent.TButton', 
                font=('Segoe UI', 10, 'bold'), 
                foreground='white', 
                background="#520480",  # Фирменный зеленый цвет кнопок GitHub
                padding=(12, 6),
                borderwidth=0)
style.map('Accent.TButton', background=[('active', "#330346")])  # Цвет при наведении

# Основной контейнер с отступами от краев окна
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill='both', expand=True)

# Заголовок поля ввода
ttk.Label(main_frame, text='Имя репозитория (например, kubernetes):').pack(anchor='w', pady=(0, 6))

# Строка для поля ввода и кнопки в один ряд
input_frame = ttk.Frame(main_frame)
input_frame.pack(fill='x', pady=(0, 15))

entry = ttk.Entry(input_frame, font=('Segoe UI', 10))
entry.insert(0, 'kubernetes')
entry.pack(side='left', fill='x', expand=True, padx=(0, 10))

btn = ttk.Button(input_frame, text='Получить данные', style='Accent.TButton', command=get_data)
btn.pack(side='right')

# Поле вывода результата с рамкой и красивым шрифтом
output = tk.Text(main_frame, 
                 height=15, 
                 font=('Consolas', 10),  # Моноширинный шрифт для JSON/данных
                 bg="#ffffff", 
                 fg='#24292f',
                 relief='flat', 
                 highlightthickness=1, 
                 highlightbackground='#d0d7de',  # Тонкая серая рамка в стиле GitHub
                 padx=10, 
                 pady=10)
output.pack(fill='both', expand=True)

root.mainloop()
