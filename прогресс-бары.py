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


def chek_time_now() : # Актуальное время вплоть до сантисекунд 
  while True: 
    time_now = str(datetime.datetime.now())[11:-4]
    print(f"\r{time_now}", end="", flush=True), time.sleep(0.01)


def calc_datetime(get_datetime) : # калькулятор дат и времени \ ЗАКОНЧИТЬ
  time_now = str(datetime.datetime.now())[:-7]
  date_0 = time_now[:-9].split("-")
  time_0 = time_now[11:].split(":")
  date_1 = get_datetime[:-9].split("-")
  time_1 = get_datetime[11:].split(":")
  for j in range(len(date_0)): date_0[j] = int(date_0[j])
  for j in range(len(date_1)): date_1[j] = int(date_1[j])
  for j in range(len(time_0)): time_0[j] = int(time_0[j])
  for j in range(len(time_1)): time_1[j] = int(time_1[j])
  time_resolut = f"{date_1[0]-date_0[0]}-{date_1[1]-date_0[1]}-{-date_1[2]-date_0[2]} {time_1[0]-time_0[0]}:{time_1[1]-time_0[1]}:{time_1[2]-time_0[2]}"
  print(time_resolut)
get_datetime = "2026-09-15 00:00:00"
#calc_datetime(get_datetime)


def timer_minutes_seconds():
  import os, time

  if os.name == "nt": os.system("color") # активация ansi

  while True:
    try:
      minutes = int(input("minutes: "))
      seconds = int(input("seconds: "))

      if seconds >= 60: 
        minutes += seconds / 60
        seconds = 1
      print(minutes, seconds)
      exit()

      loop = minutes * 60 + seconds
      color = ""

      os.system('cls')
      for i in range(loop):

        minutes1 = minutes - (seconds) / 60

        if minutes < 1 and seconds > 30: color = "\033[34m"
        if minutes < 1 and seconds < 30: color = "\033[31m"

        time.sleep(1)

        print(f"\r {color} {minutes1} {loop - i}", end="", flush=True)
        
      print("\n time is up"); time.sleep(5)
      continue

    except ValueError: print("э цифры нормально вводи да"); time.sleep(1)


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