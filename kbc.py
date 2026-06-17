questions = [
    ["Which language was used to craete facebook?","python","French","javascript","php","none",4],
    ["Who created python?","Dennis Riche","Guido van ROssum","james Gosiling","Bajarne","none",2],
    ["Which function is used to display output in python?","input()","display()","show()","print()","none",4],
    ["Which file extension is used for python files?",".java",".html",".py",".cpp","none",3],
    ["Python is a ____ language?","low-level","Machine","High-level","Assembly","none",3],
    ["Which data type is used for decimal numbers in Python?","int","str","bool","float","none",4],
    ["Which keyword is used foe decimal numbers in python?","function","create","def","make","none",3],

]

levels = [1000,2000,3000,5000,10000,20000,30000]

money = 0

for i in range(0,len(questions)):
     question = questions[i]

     print(f"\n Question for Rs.{levels[i]}\n")
     print(question[0])
     print(f"1.{question[1]}          2. {question[2]}")
     print(f"3.{question[3]}          4. {question[4]}")
     reply = int (input(" Enter your answer with the option number only"))
     if reply == question[-1]:
          print(f"Correct answer,You have won RS.{levels[i]}")
          money = levels[i]
          if i  == 2:
               money=3000
          elif i==4:
               money=10000
          elif i==6:
               money==30000 
     else:
               print("Wrong Answer") 
               break             
        
print(f"You have Won Money which is {money}")