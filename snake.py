
import time
from os import system, name
from random import choice as random_choice

from keyboard import is_pressed as keyboard_is_pressed

if name == 'nt': clearOutput = "cls"
else: clearOutput = "clear"


i = "." # заполнение поля главного
j = " " # заполнение списка пробелов в матрице
s = " " # заполнение поля змейки

#                y1 y2     x1 x2   ramka c    filling c   title c  position
#GENERAL_FIELD = ((0, 15), (0, 35), "\033[0m", "\033[0m", "\033[0m", 0)

#SNAKE_FIELD = ((5, 9), (10, 22), "\033[32m", "\033[0m", "\033[33m", 1)
#SNAKES_INFO = ((5, 9), (23, 26), "\033[31m", "\033[0m", "\033[0m", 2)



class field:
    def __init__(
         self, 
         title: str="None",
         x: list=[0, 0],
         y: list=[0, 0],
         colorRamka: str="\033[0m",
         colorFilling: str="\033[0m",
         colorHeader: str="\033[0m",
         position: int=0
      ):
      self.title = title
      self.y = y
      self.x = x
      self.colorRamka = colorRamka
      self.colorFilling = colorFilling
      self.colorHeader = colorHeader
      self.position = position
      
    def render(self):
       pass


""" Создане окон """
GENERAL_FIELD = field(title="general",y=[0, 15],x=[0, 35], colorRamka="\033[0m",colorFilling="\033[0m",colorHeader="\033[0m", position=0)
SNAKE_FIELD = field(title="snake", y=[5, 9],x=[10, 22], colorRamka="\033[0m",colorFilling="\033[0m",colorHeader="\033[33m", position=1)
SNAKES_INFO = field(y=[5, 9],x=[23, 26], colorRamka="\033[31m",colorFilling="\033[0m",colorHeader="\033[31m", position=3)
NOTES_FIELD = field(title="Notes", y=[8, 12],x=[2, 7], colorRamka="\033[32m",colorFilling="\033[0m",colorHeader="\033[33m", position=2)
TOOLS_FIELD = field(title="Tools", y=[1, 5],x=[1, 9], colorRamka="\033[36m",colorFilling="\033[0m",colorHeader="\033[32m", position=4)





body = "*"
head = "0"
colorBody = "\033[32m"
colorHead = "\033[33m"
long = 3
speed = 1

apple = "%"
apple_crd = [0, 0]
appleStatus = True

score = 0
action = False

mainCycleNum = 0
snakeBranCycleNum = 0
c_y = SNAKE_FIELD.y[0]
c_x = SNAKE_FIELD.x[0]
letter = "s"
pauseFlag = False
resetFlag = False

crd_history = [[letter,c_y-2, c_x],[letter,c_y-1, c_x],[letter,c_y, c_x]]
long_info = []

timeStamp = [0, 0, 0, 0]

windowsFlags = [False, False, False, False, False]

hist = []


r = ['─','─','│','│', ['┌', '┐', '└', '┘','┬','┴','├','┤','┼']]
                       
l = [j for x in range(GENERAL_FIELD.y[1])]

a = [] # Установка координат поля на основе габаритов
for y in range(GENERAL_FIELD.y[1]): 
   a.append([i for x in range(GENERAL_FIELD.x[1])])


notes = ["купить покушать", "поиграть в гд", "писать бота"]
def notes_render():
  for y in range(NOTES_FIELD.y[0], NOTES_FIELD.y[1]+1):
      #print(y < len(notes), y, len(notes))
      for x in range(NOTES_FIELD.x[0], NOTES_FIELD.x[1]+1):
        
          for cc in range(len(notes)):
            for ii in range(len(notes[cc])):
              #print(ii, cc)
              a[y][x] = notes[cc][ii]


lines = []

#def generalRamka():
   
def matrix_setup():  # Установка матричных линий 
    global lines
    while len(lines) < len(a):
        lines.append("")

    def ramkaMaker(FAILD):
      if lineA != FAILD.y[0]-1 and lineA != FAILD.y[1]+1:
          space = f"{l[pixel]}" 
      else: 
          if pixel != FAILD.x[1]+1:
              space = f"{r[0]}"
          else: space = f"{l[pixel]}"
      return space 
    
    lines = ["" for _ln in range(len(lines))]
    for lineA in range(len(a)):
      for pixel in range(len(a[lineA])): #{ramkaMaker(GENERAL_FIELD)}
          lines[lineA] += f"{a[lineA][pixel]} "  # отрисовка пикселей на линиях 

          """ Общее Поле """
          a[0][pixel] = r[0]  # верхняя и нижняя рамки общего поля
          a[-1][pixel] = r[1] 
      a[lineA][0] = r[2]  # левая и правая рамки общего поля
      a[lineA][-1] = r[3]  

      # Уголки рамки общего поля
      a[0][0] = r[4][0]
      a[0][-1] = r[4][1]
      a[-1][0] = r[4][2]
      a[-1][-1] = r[4][3]


      """ Окно Змейки """
    def window(FIELD):

        if windowsFlags[FIELD.position] == False: # производится только один раз
            windowsFlags[FIELD.position] = True

        # Заполнение поля 
        for y in range(FIELD.y[0]-1, FIELD.y[1]+1): 
            for x in range(FIELD.x[0]-1, FIELD.x[1]+1):
              a[y][x] = s

        FIELD.render()  # отрисовка содержимого окна

        if FIELD.title != "None":
          rr = f"{r[0] * FIELD.x[0]}{r[0]}{FIELD.title}{r[0] * 2 * ((FIELD.x[1]+1 - FIELD.x[0]-1) - len(FIELD.title))}"
        else: rr = r[0]

        for pixel in range(FIELD.x[0]-1, FIELD.x[1]+1):  # верхняя и нижняя рамки поля 
          if FIELD.title != "None": a[FIELD.y[0]-1][pixel] = f"{FIELD.colorHeader}{rr[pixel]}{GENERAL_FIELD.colorHeader}"
          else:  
             a[FIELD.y[0]-1][pixel] = f"{FIELD.colorRamka}{r[0]}{GENERAL_FIELD.colorRamka}" 
          a[FIELD.y[1]+1][pixel] = f"{FIELD.colorRamka}{r[1]}{GENERAL_FIELD.colorRamka}" 


        for lineY in range(FIELD.y[0]-1, FIELD.y[1]+1): # боковушки поля
          a[lineY][FIELD.x[0]-1] = f"{FIELD.colorRamka}{r[2]}{GENERAL_FIELD.colorRamka}"  
          a[lineY][FIELD.x[1]+1] = f"{FIELD.colorRamka}{r[3]}{GENERAL_FIELD.colorRamka}"  

        # Уголки рамки поля
        a[FIELD.y[0]-1][FIELD.x[0]-1] = r[4][0]
        a[FIELD.y[0]-1][FIELD.x[1]+1] = r[4][1]
        a[FIELD.y[1]+1][FIELD.x[0]-1] = r[4][2]
        a[FIELD.y[1]+1][FIELD.x[1]+1] = r[4][3]

        """
        if GENERAL_FIELD[0][1] - SNAKE_FIELD[0][1] > 2:
          a[SNAKE_FIELD[0][1]+1][SNAKE_FIELD[1][0]-1] = r[4][6]
          a[SNAKE_FIELD[0][1]+1][SNAKE_FIELD[1][1]+1] = r[4][7]

        if GENERAL_FIELD[1][1] - SNAKE_FIELD[1][1] > 2:
          a[SNAKE_FIELD[0][0]-1][SNAKE_FIELD[1][1]+1] = r[4][4]
           
          
          if GENERAL_FIELD[0][1] - SNAKE_FIELD[0][1] > 2:
             a[SNAKE_FIELD[0][1]+1][SNAKE_FIELD[1][1]+1] = r[4][3]
  
          if SNAKE_FIELD[0][0] - GENERAL_FIELD[0][0] > 1:
             a[SNAKE_FIELD[0][0]-1][SNAKE_FIELD[1][1]+1] = r[4][1]

             a[SNAKE_FIELD[0][1]+1][SNAKE_FIELD[1][0]-1] = r[4][2]
           
             if SNAKE_FIELD[1][0] - GENERAL_FIELD[1][0] < 1:
               a[SNAKE_FIELD[0][0]-1][SNAKE_FIELD[1][0]-1] = r[4][6]
               a[SNAKE_FIELD[0][1]+1][SNAKE_FIELD[1][0]-1] = r[4][7]
        """


    """ Вызов всех необходимых окон """
    #window(((2, 4), (1, 10), "\033[0m", "\033[0m", "\033[0m", 3), title="Tools")
    NOTES_FIELD.render = notes_render
    window(NOTES_FIELD)

    window(TOOLS_FIELD)

    SNAKE_FIELD.render = snake_render
    window(SNAKE_FIELD) 
    window(SNAKES_INFO)
    






def output():
    try:
      global score, c_x,c_y, crd_history,letter,long,long_info, hist, apple_crd, pauseFlag, timeStamp

      matrix_setup()

      lines[0] = f"{lines[0]}| Score: {score} [ x: {c_x} y: {c_y}]"
      lines[1] = f"{lines[1]}| MainTacts [{len(crd_history)}] SnakeTacts [{snakeBranCycleNum}]  {letter}"
      lines[2] = f"{lines[2]}| {time.time()-timeStamp[0]:.4f} {time.time()-timeStamp[1]:.4f}"
      lines[3] = f"{lines[3]}| Snake's long: {long}"
      lines[4] = f"{lines[4]}| LongInfo: {long_info[-3:]}"
      lines[5] = f"{lines[5]}| Hist: {hist[0:1]}"
      lines[6] = f"{lines[6]}| AppleCRD: {apple_crd} PauseFlag: {pauseFlag}"
      lines[7] = f"{lines[7]}| CRDHistory: {crd_history[-3:]}"

      for line in range(len(lines)):
         print(lines[line], "\033[K")  # вывод линий
      #print(end="\033[K", flush=True)
      print(f"\r\033[{GENERAL_FIELD.y[1]}F", end="", flush=True)

    except KeyboardInterrupt: return 1


def output_msg(msg:str, FIELD:tuple, y,x, histIndex:int, mode:bool):
  global hist

  while True:
    if mode == True: # set msg

      while len(hist) <= FIELD.y[1]-FIELD.y[0]:
         hist.append([j for _ in range(FIELD.x[0]-1, FIELD.x[1]+1)])
         

      if len(msg) <= FIELD.y[1]:

        if x+len(msg) <= FIELD.x[1]:

          if len(hist) > histIndex:

            for symbol in range(len(msg)):
                hist[histIndex][symbol] = a[y][symbol]

            for symbol in range(len(msg)):
                a[y][x+symbol] = msg[symbol]

        else: print('превышена длина сдвига')
      else: print('превышена длина сообщения')
    
    else: # unset msg
      for symbol in range(len(msg)):
          #print(x+symbol)
          a[y][x+symbol] = hist[histIndex][x+symbol]
    
    break


"""output_msg("pause", SNAKE_FIELD, 5,4, 0, True)
output_chart()

time.sleep(1)

output_msg("pause", SNAKE_FIELD, 5,4, 0, False)
output_chart()"""


def keyboard_tracking():
    global letter, pauseFlag
    if keyboard_is_pressed('w'): letter = 'w'
    if keyboard_is_pressed('s'): letter = 's'
    if keyboard_is_pressed('a'): letter = 'a'
    if keyboard_is_pressed('d'): letter = 'd'
    if keyboard_is_pressed(' '): letter = ' '

    if keyboard_is_pressed('esc'): 
       letter = 'esc'
       if time.time() - timeStamp[1] >= 0.5:
         timeStamp[1] = time.time()

         if pauseFlag == True:
            output_msg("pause", SNAKE_FIELD, 3,2, 0, True)
            pauseFlag = False
         else: 
            output_msg("pause", SNAKE_FIELD, 3,2, 0, False)
            letter = crd_history[-1][0]
            pauseFlag = True


"""def notes_render():
    for y in range(NOTES_FIELD.y[0], NOTES_FIELD.y[1]):
      for x in range(NOTES_FIELD.x[0], NOTES_FIELD.x[1]):
         a[y][x] = "2"
         """
       
  


def snake_render():
    for b in long_info:  # прорисовка координат тела
      a[b[1]][b[2]] = body
    a[c_y][c_x] = head  # прорисовка координат башки
  
    a[ long_info[0][1] ][ long_info[0][2] ] = s  # удаление пикселей с былых координат хвоста

    if appleStatus == False:
      a[apple_crd[0]][apple_crd[1]] = apple # прорисовка яблока 


def snake_brain():
  global score, apple,appleStatus,apple_crd,  c_x,c_y, crd_history,long_info,long,letter, timeStamp, pauseFlag, resetFlag, hist

  if letter == 'esc': 
     return 2
  
  def offset(pressedLetter):
    global c_y, c_x
    if pressedLetter == 'w':
      c_y -= 1
      c_y = c_y if c_y >= SNAKE_FIELD.y[0] else SNAKE_FIELD.y[1]
    if pressedLetter == 's':
      c_y += 1
      c_y = c_y if c_y <= SNAKE_FIELD.y[1] else SNAKE_FIELD.y[0]
    if pressedLetter == 'a':
      c_x -= 1
      c_x = c_x if c_x >= SNAKE_FIELD.x[0] else SNAKE_FIELD.x[1]
    if pressedLetter == 'd':
      c_x += 1
      c_x = c_x if c_x <= SNAKE_FIELD.x[1] else SNAKE_FIELD.x[0]
  
  if letter == 'w': 
    if crd_history[-1][0] != 's': offset("w")
    else: letter = "s"; offset("s")
  if letter == 's':
    if crd_history[-1][0] != 'w': offset("s")
    else: letter = 'w'; offset("w")
  if letter == 'a':
    if crd_history[-1][0] != 'd': offset("a")
    else: letter = 'd'; offset("d")
  if letter == 'd':
    if crd_history[-1][0] != 'a': offset("d")
    else: letter = 'a'; offset("a")
  if letter == ' ': return 0

  crd_history.append([letter, c_y, c_x])

  long_info = crd_history[-long:]  # координаты тела змейки 

  snake_render() # отрисовка тела

  
  if resetFlag == True:  # Если покушал себя 
    output_msg("братан", SNAKE_FIELD, 3,2, 0, True)
    output_msg("себя", SNAKE_FIELD, 4,3, 0, True)
    output_msg("покушал", SNAKE_FIELD, 5,2, 0, True)
    return 1
  for crd in long_info[:-1]:
    if long_info[-1][1] == crd[1] and long_info[-1][2] == crd[2]: 
      resetFlag = True
    

  if appleStatus == True:  # Яблоко спавним 
    # Множество занятых клеток
    snake_cells = {(segment[1], segment[2]) for segment in long_info}
    # Поиск свободных клеток на поле
    free_cells = [
        (y, x)
        for y in range(SNAKE_FIELD.y[0], SNAKE_FIELD.y[1])
        for x in range(SNAKE_FIELD.x[0], SNAKE_FIELD.x[1])
        if (y, x) not in snake_cells
    ]
    if free_cells: # выбираем случайную свободную клетку (если место ещё есть)
        apple_crd = list(random_choice(free_cells))
        a[apple_crd[0]][apple_crd[1]] = apple
        appleStatus = False
    else: # все клетки заняты
        output_msg("ПОБЕДА!", SNAKE_FIELD, 2,2, 0, True)

  if appleStatus == False and c_y == apple_crd[0] and c_x == apple_crd[1]: # если яблоко ам ам 
      a[apple_crd[0]][apple_crd[1]] = head
      score += 1
      long += 1
      appleStatus = True



def main():
    global mainCycleNum,snakeBranCycleNum, score, timeStamp, resetFlag

    for el in range(len(timeStamp)):
       timeStamp[el] = time.time()

    flags = [False, False, False]

    speed = 0.3

    system(clearOutput)
    while True:
      try:
        time.sleep(0.05)  # общий такт  
        mainCycleNum += 1

        keyboard_tracking()
        
        if time.time() - timeStamp[0] >= speed: # такт передвижения 
          timeStamp[0] = time.time()

          ssnake = snake_brain()
          snakeBranCycleNum += 1
          if ssnake == 0: break

          if flags[0] == True: break
          if ssnake == 1: 
             flags[0] = True

          output()

      except KeyboardInterrupt: break

   #a[int(snake_crd[0])][int(snake_crd[1])] = c + a[int(index_x)][int(index_y)]+Style.RESET_ALL


_main = main()

