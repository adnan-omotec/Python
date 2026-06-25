try:
    choice=0
    for i in range(1,5):
        choice=int(input("enter number from 1 to 10:"))
        if choice==1:
            score+=1
    print(score)
except NameError:
    print("something went wrong")
except Exception:
    print('something else')

