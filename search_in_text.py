

import os 
import json
import time
import colorama


colorama.init()

LINE_NUM_COLOR = colorama.Fore.GREEN
COLOR = colorama.Fore.YELLOW
RESET_COLOR = colorama.Fore.RESET

flag_search = [0, []]

word_list = []
symbols_list = []
crd = []

def search() :
    while True: 
        os.system("cls")
        print("Поиск символов внутри текстовых документов")
        print("поддерживаемые форматы: .txt, .json")
        #directory = input("путь к файлу: ")
        directory="D:/.profile/desktop/test.txt"
        if directory == 'exit' or directory == ' ': exit()
        try: 
          with open(directory, 'r', encoding="UTF-8") as filek:
            lines_list = filek.read().split('\n')
        except FileNotFoundError: 
          print("ошибка.", directory, "не найден")#; time.sleep(1)
          continue
        else:
            print(lines_list); #time.sleep(1)
            for outputLine in range(len(lines_list)):
                print(LINE_NUM_COLOR+str(outputLine+1),RESET_COLOR, lines_list[outputLine]); time.sleep(0.05)

            while True:
              search_text = input("текст: ")
              if search_text == ' ' or search_text == 'exit': break
              print(f" «{search_text}» :")
              c = 0
              crds = []
              for string_num in range(len(lines_list)):
                  word_list.append(lines_list[string_num].split(" "))
                  
                  if search_text in lines_list[string_num]:

                    #for word_num in range(len(word_list[string_num])):
                    #    if search_text == word_list[string_num][word_num]: 
                    #      c += 1
                    #      crd.append([string_num, word_num, word_num + len(word_list[string_num][word_num])])

                    #resolut = lines_list[string_num]
                    #for s in range(len(crd)):
                    # resolut += COLOR + lines_list[string_num][crd[s][1]:crd[s][2]:] + RESET_COLOR

                    line = lines_list[string_num]
                    crd_1 = 0; crd_2 = 0

                    crd_in_line = []

                    while search_text in line:
                         crd_1 = line.find(search_text)
                         crd_2 = crd_1 + len(search_text)

                         #print('---', line)
                         crd_in_line.append([crd_1, crd_2])
                         c += 1
                         line = ('#'*crd_2)+line[crd_2:]
                         #time.sleep(0.3)

                    crds.append(crd_in_line)

              print(crds, c)
              #print(type(crds))
                    
              result = []

              for subList in crds:
                print("[sybList]", subList)

                for i in range(len(crds[subList])):
                  print(crds[subList][i][0])

                  result.append(
                     lines_list[string_num][:subList[i][0]]  # текст до искомого
                     + COLOR + 
                     lines_list[string_num][subList[i][0]:subList[i][1]:]  # искомое
                     + RESET_COLOR + 
                     lines_list[string_num][subList[i][1]:]  # текст после искомого
                  )

              print('result', result)
              for l in result:                     
                print(LINE_NUM_COLOR+str(string_num+1)+RESET_COLOR, l)

              time.sleep(0.01)

                  #resolut = lines_list[string_num]
                  #for s in range(len(crd)):
                  # resolut += COLOR + lines_list[string_num][crd[s][1]:crd[s][2]:] + RESET_COLOR
                  
                 # else: 
                  #  print(LINE_NUM_COLOR+str(string_num+1),RESET_COLOR, lines_list[string_num]); time.sleep(0.01)

              print('++++', crds, c)
              #print(word_list, '\n')
              #print(symbols_list)
              #print(crd)
              #print(c); time.sleep(5)
              continue
        continue
            
_search = search() 
    
