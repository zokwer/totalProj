# структуры данных
# Список - List
# Списки имеют индексы

# my_list = list(range(10))
# my_list = (11,21,54,False,False,"he")
# my_list.
# print(my_list 1{})

# my_list.apend(4634) # Добовление в конце списка
# my_list.insert(0,"start of list") # Добовление перед индекса
# my_list.pop() # Удаление элемента по индексу. Без аргументов удаляет последний
# my_list.remove(False) # Удаление элемента по значению
# my_list.index(False) # Поиск элемента по значению и возращение его индекса 
# my_list.count(11) # Возравщает количество искрмых элементовруемого
# my_list.extend({4,456,764,745,85}) # Добовляет значение итерируемого объекта в конце списка.
# my_list.reverse() # Переворачивает список
# my_list.sort(reverse=True) # Сортирует список от меньшему к большего. Порядок можно изменить при 
#                            # помощи reverse=True
# my_list2 = my_list + my_list(1)

# # Кортеж(Tuple)
# # Кортеж - это не мутируемый список
# # Кортежи имеют индексы и срезы.

# tup = tuple(["h", "e", "l", "o"])
# tup1 =(35, False,55.5,None)
# tup1.index() # Возращает количестко искомых элементов
# tup1.index() # Поиск элементов по значению и возвращение его инднкса
# max(tup) # глобальная функция применяемая к любым структурам данных. возвращает самое большое значение.
# min(tup) # глобальная функция применяемая к любым структурам данных. возвращает самое маленькое значение.
# sum(tup) # глобальная функция применяемая к любым структурам данных. возвращает сумму элементов структуры данных.

# # print(max(tup))

# # Множество(set)
# # Не имеют индексов
# # Множество можно преставить как мешок со случайным порядком элементов. 
# # Не имеют дубликатов

# # sett = set([1,2,3,4,5])
# # settl= {"f",False,55,5,None}

# # print(sett,settl,sep='\n')

# # Замыкание это возможность использования запоминания внешной облости видимости .
# # все что написанно  
# # все что имеет отступы локальная ....

# # Работа с файлами.txt
# # file = open("text.txt" , "a" , encoding="utf-8")
# # file.write("Салам молекум братья и сестры")
# # file.close()
# # file = open("text.txt" , "r" , encoding="utf-8")

# if show_ships:
#     for (r, c) in ship_cells:
#         rect = pygame.Rect(offset_x + c*CELL_SIZE + 1, offset_y + r*CELL_SIZE + 1, CELL_SIZE -2, CELL_SIZE - 2 )
#         pygame.draw.rect(self.screen, GRAY, rect)

#     for (r, c) in hits:
#          rect = pygame.Rect(offset_x + c*CELL_SIZE + 1, offset_y + r*CELL_SIZE + 1, CELL_SIZE -2, CELL_SIZE - 2 )
#          pygame.draw.rect(self.screen, RED, rect)
         
#     for (r, c) in misses:
#          center = (offset_x + c*CELL_SIZE + CELL_SIZE // 2 ,  offset_y + r*CELL_SIZE + CELL_SIZE // 2 )
#          pygame.draw.circle(self.screen, WHITE,centr, CELL_SIZE // 4)
        

# import random 

# class Ship:
#      def __init__(self, length, start_row, start_col, orientation):
#           self.length = length
#           self.orientation =  orientation
#           self.coordination = []
#           if orientation == "h":
#                for i in range(length):
#                     self.coordination.append((start_row, start_col + i))
#           else:
#                for i in range(length):
#                     self.coordination.append((start_row + i, start_col))
#           self.hits = [False] * length

                    
#      def is_aflot(self):
#          return not all(self.hits)
     
#      def hit(self, row, col):
#           for i, (r, c) in enumerate(self.coordinates):
#                if r == row and c == col:
#                     self.hits[i] = True
#                     return True
#                return False
        


# ИГРА ЗМЕЙКА 



# import pygame 
# import time
# import random

# pygame.init()

# # Цвета
# white = (255, 255, 255)
# black = (0, 0, 0)
# red = (213, 50, 80)
# green = (0, 255, 0)

# # Размеры экрана
# dis_width = 600
# dis_height = 400

# # Настройки игры
# snake_block = 10
# snake_speed = 15

# # Инициализация экрана
# dis = pygame.display.set_mode((dis_width, dis_height))
# pygame.display.set_caption('Змейка на Python')
# clock = pygame.time.Clock()
# font_style = pygame.font.SysFont(None, 30)



# def message(msg, color):
#     mesg = font_style.render(msg, True, color)
#     dis.blit(mesg, [dis_width / 6, dis_height / 3])

# def draw_snake(snake_block, snake_list):
#     for x in snake_list:
#         pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])


        
# def gameLoop():
#     game_over = False

#     # Начальная позиция змейки
#     x1 = dis_width / 2
#     y1 = dis_height / 2

#     # Изменение позиции
#     x1_change = 0
#     y1_change = 0

#     # Список сегментов змейки
#     snake_list = []
#     length_of_snake = 1

#     # Позиция еды
#     foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
#     foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0

#     while not game_over:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 game_over = True
#             if event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_LEFT:
#                     x1_change = -snake_block
#                     y1_change = 0
#                 elif event.key == pygame.K_RIGHT:
#                     x1_change = snake_block
#                     y1_change = 0
#                 elif event.key == pygame.K_UP:
#                     y1_change = -snake_block
#                     x1_change = 0
#                 elif event.key == pygame.K_DOWN:
#                     y1_change = snake_block
#                     x1_change = 0

#         # Проверка на выход за границы
#         if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
#             game_over = True

#         # Обновление позиции
#         x1 += x1_change
#         y1 += y1_change

#         # Отрисовка фона и еды
#         dis.fill(black)
#         pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])

#         # Логика змейки
#         snake_head = []
#         snake_head.append(x1)
#         snake_head.append(y1)
#         snake_list.append(snake_head)
#         if len(snake_list) > length_of_snake:
#             del snake_list[0]

#         # Проверка столкновения с собой
#         for x in snake_list[:-1]:
#             if x == snake_head:
#                 game_over = True

#         draw_snake(snake_block, snake_list)
#         pygame.display.update()

#         # Проверка поедания еды
#         if x1 == foodx and y1 == foody:
#             foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
#             foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
#             length_of_snake += 1

#         clock.tick(snake_speed)

#     pygame.quit()
#     quit()

# gameLoop()


# игра в числа 


import tkinter as tk
import random

# Создаём главное окно
window = tk.Tk()
window.title("Угадай число!")
window.geometry("400x200")

# Генерируем случайное число
secret_number = random.randint(1, 100)
attempts = 0



# Метка с инструкцией
instruction_label = tk.Label(window, text="Я загадал число от 1 до 100. Попробуй угадать!", font=("Arial", 12))
instruction_label.pack(pady=10)

# Поле для ввода числа
guess_entry = tk.Entry(window, font=("Arial", 14), width=10)
guess_entry.pack(pady=5)

# Метка для вывода результатов
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Метка для подсчёта попыток
attempts_label = tk.Label(window, text="Попыток: 0", font=("Arial", 10))
attempts_label.pack()



def check_guess():
    global attempts
    try:
        # Получаем число из поля ввода
        user_guess = int(guess_entry.get())
        attempts += 1

        # Обновляем счётчик попыток
        attempts_label.config(text=f"Попыток: {attempts}")

        # Сравниваем числа и выводим подсказку
        if user_guess < secret_number:
            result_label.config(text="Слишком маленькое! Попробуй больше.", fg="blue")
        elif user_guess > secret_number:
            result_label.config(text="Слишком большое! Попробуй меньше.", fg="orange")
        else:
            result_label.config(text=f"Поздравляю! Ты угадал за {attempts} попыток!", fg="green")
            # Блокируем поле ввода после победы
            guess_entry.config(state="disabled")
    except ValueError:
        result_label.config(text="Введи целое число!", fg="red")

        
        
# Кнопка для проверки
check_button = tk.Button(window, text="Проверить", command=check_guess, font=("Arial", 12), bg="lightblue")
check_button.pack(pady=10)

# Функция для перезапуска игры
def restart_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="")
    attempts_label.config(text="Попыток: 0")
    guess_entry.config(state="normal")
    guess_entry.delete(0, tk.END)

# Кнопка перезапуска
restart_button = tk.Button(window, text="Новая игра", command=restart_game, font=("Arial", 10), bg="lightgreen")
restart_button.pack(pady=5)

# Запускаем главный цикл
window.mainloop()