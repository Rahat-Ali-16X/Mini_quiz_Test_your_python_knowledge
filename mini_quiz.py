#MINI QUIZ APP

print("\nLer's test your python knowledge by this MIni Quiz:-\n")

questions = [
    
       { 'question' : '1)What is correct file extension for a python file?',
        'options': ['A) .py' , 'B) .python' , 'C) .pt' , 'D) .p'],
        'answer' : 'A'
       },
    
        
        {'question' : '2) Which keyword is used to define a function in Python?',
        'options' : ['A) function', 'B) def', 'C) fun','D) define'],
        'answer' : 'B'
        },
        
        {'question' : '3) What does the len() do ?',
        'options' : ['A) Add numbers','B) Count items','C) Prints output', 'D) Stops program'],
        'answer' : 'B'
        },
       
         {
        "question": "4) What data type is [1, 2, 3]?",
        "options": ["A) Tuple", "B) Dictionary", "C) List", "D) Set"],
        "answer": "C"
        },
    {
        "question": "5) Which symbol is used for comments in Python?",
        "options": ["A) //", "B) <!-- -->", "C) #", "D) /* */"],
        "answer": "C"
    }     

]

score = 0     

for q in questions:
    print(q["question"])
    for opt in q["options"]:
                print(opt)   
    
    while True:
        user_answer  = input("\nChoose the correct option [A/B/C/D] : ").upper()
        if user_answer in ["A","B","C","D"]:
            if user_answer == q["answer"]:
                print("Your answer is correct ✅.\n")
                score += 10
                                     
            elif user_answer != q["answer"]:
                print("Incorrect Answer❌!\n")
            break
        else:
            print("INVALID INPUT!,PLEASE ENTER A,B,C or D.")

print("Quiz Completed👋.")       
print("You have scored:" ,score,"/50🎉")     
                                                            
                                                       
                                                           
                                 
                                 
                                 
                
        
         





    
  

  
    
    

        