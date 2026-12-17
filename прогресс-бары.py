import time
import datetime
import os



def loading() :
    while True:
      try: # чёрточки
        print(f"\r | ", end="", flush=True);time.sleep(0.3)
        print(f"\r / ", end="", flush=True);time.sleep(0.3)
        print(f"\r ─ ", end="", flush=True);time.sleep(0.3)
        print(f"\r \\ ", end="", flush=True);time.sleep(0.3)
        print(f"\r | ", end="", flush=True);time.sleep(0.3)
        print(f"\r / ", end="", flush=True);time.sleep(0.3)
        print(f"\r ─ ", end="", flush=True);time.sleep(0.3)
        print(f"\r \\ ", end="", flush=True);time.sleep(0.3)
      except KeyboardInterrupt: break 
      

def loading2() :
    while True:
      try: # спецсимволы
        print(f"\r @ ", end="", flush=True);time.sleep(0.3)
        print(f"\r # ", end="", flush=True);time.sleep(0.3)
        print(f"\r $ ", end="", flush=True);time.sleep(0.3)
        print(f"\r % ", end="", flush=True);time.sleep(0.3)
        print(f"\r ^ ", end="", flush=True);time.sleep(0.3)
        print(f"\r & ", end="", flush=True);time.sleep(0.3)
        print(f"\r * ", end="", flush=True);time.sleep(0.3)
      except KeyboardInterrupt: break 


def loading3() :
    while True:
      try: # стрелочки
        print(f"\r ⬆ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⬈ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⮕ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⬊ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⬇ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⬋ ", end="", flush=True);time.sleep(0.3)
        print(f"\r ⬅ ", end="", flush=True);time.sleep(0.3)
      except KeyboardInterrupt: break 

def loading4() :
  while True:
    try: # точки
      print(f"\r .", end="", flush=True);time.sleep(0.3)
      print(f"\r ..", end="", flush=True);time.sleep(0.3)
      print(f"\r ...", end="", flush=True);time.sleep(0.3)
      print(f"\r     ", end="", flush=True);time.sleep(0.3)
    except KeyboardInterrupt: break 

def loading5() :
  while True: 
   try: # английсикй алфавит
    bukvary = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    bukva = 0
    while bukva < len(bukvary):
      print("\r", bukvary[bukva], end="", flush=True), time.sleep(0.1)
      bukva += 1
   except KeyboardInterrupt: break

def loading6() : # В одной строке. 0-100%. задержка - 0.01
  for a in range(101):
    print(f"\r{a}%", end="", flush=True)
    time.sleep(0.01)

def loading7() : # Загрузка 0-100%. Шаг: 10%. Задержка: 0.5
  for i in range(11):
    print(f"\rЗагрузка: {i * 10}%", end="", flush=True)
    time.sleep(0.5)
  print("\nГотово!")

def loading8() : # прогресс-бар шкалы загрузки 0-100%
  bar = "▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒"
  print(" loading")
  for num in range(len(bar)+1):
    time.sleep(0.3)
    bar = "▓" * num + bar[num:]
    print(bar, str(num*5)+"%", end='\r', flush=True)
  print("\ncompleted")


def loading9() : # прогресс-бар шкалы загрузки 0-100% НЕДОРАБОТАНО
  bar = "━━━━━━━━━━━━━━━━━━━━"
  print(" loading")
  for num in range(len(bar)+1):
    time.sleep(0.3)
    bar = f"\033[32m{'━'*num + bar[num:]}\033[K"
    print('\r', bar, str(num*5)+"%", end='', flush=True)
  print("\ncompleted")


def check_time_now() : # Актуальное время вплоть до сантисекунд 
  while True: 
    time_now = str(datetime.datetime.now())[11:-4]
    print(f"\r{time_now}", end="", flush=True), time.sleep(0.01)



def timer_minutes_seconds(minutes, seconds):
  from os import name; import time

  if os.name == "nt": os.system("color") # активация ansi
  #os.system('cls' if name == "nt" else 'clear')
  
  loop = 0
  while True:
    try:
      loop += 1
  
      if seconds >= 60: 
        minutes += seconds // 60
        seconds = seconds % 60

      if loop >= 60 or seconds <= 0:
        minutes -= 1
        loop = 0
        if minutes < 1: seconds = 59
        
      else: seconds -= 1

      color = ""
      if minutes > 1 : color = "\033[32m"
      if minutes < 1 : color = "\033[31m"

      

      print(f"\r {color} {minutes} : {seconds}   {loop} \033[0m", end="", flush=True)

      if minutes <= 0 and seconds <= 0:
              print('\n',minutes, seconds)
              print("\n time is up"); time.sleep(1)
              break
      
      time.sleep(1)

    except ValueError: print("э цифры нормально вводи да"); break

timer_minutes_seconds(1, 4)


def countdown(): # отсчёт 10-0
    number = 10
    for i in range(number):
      time.sleep(1)
      countdown_num = number - i
      print("\r", countdown_num, end="", flush=True)


def connection_bar(): # соеденение с точками
    while True:
      for j in range(4):
        print(f"\r connection{'.'*j}", end="\033[K", flush=True)
        time.sleep(0.3)