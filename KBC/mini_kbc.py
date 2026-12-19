question=[['Who is the father of computer?','Charles Babbage','Charles Law','Einstein', 'Newton',1],
          ['What is the powerhouse of cell?','Chlorophyll','Ribosome','Neucleus', 'Mitocondria',4],
          ['How many teeth dos an adult have?',28,30,26, 32,4],
          ['Who is the first Nepali cricketer to play IPL?','Paras Khadka','Sandeep Lamichhane','Dipendra Singh Airee','Rohit Poudel',2],
          ['After how many years does leap ?',6,5,4,3,3],
          ['What is the color of orange?','Yellow','Tangerine','Orange','Green',2],
          ['Which country celebrates Christmas during summer?','Japan','UK','Australia','USA',3],
          ['Which has simple coding format and can be used for ML?','C','C++','JavaScript','Python',4]
          ]
levels=[1000,5000,10000,20000,30000,50000,70000,100000]
money = 0
print('Choose 0 to quit')
for i in range(len(question)):
    q=question[i]
    print(f'Question {i+1}:{q[0]}\n 1.{q[1]}\t 2.{q[2]}\n 3.{q[3]}\t 4.{q[4]}')
    reply=int(input('My option:'))
    if reply==q[5]:
       money=levels[i]
       print(f'you rAnswer is correct you have won Rs"{money}"')
    elif reply not in [0,1,2,3,4]:
           print('Not a valid entry')  
           break
    elif reply==0:
           money=levels[i-1] if i!=0 else 0
           print(f'Quit :You won Rs {money} ')
           break
    else: 
        money=levels[i-1] if i!=0 else 0 # no checkpoints added ,if added if-case is used for money in this block
        print(f' Incorrect: You won Rs.{money}')
        break
