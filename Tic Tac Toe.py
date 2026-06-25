
B=["","","","","","","","",""]

def print_board():
    print(""+B[0]+""+B[1]+""+B[2])
    print("=============")
    print(""+B[3]+""+B[4]+""+B[5])
    print("=============")
    print(""+B[6]+""+B[7]+""+B[8])

for x in range(0,9):
    int1 =int(input("Enter a position: "))

    if x%2==0:
        B[int1-1]='X'
    else:
        B[int1-1]='O'

print_board()

def check_win():
    if B[0]=='X' and B[1]=='X' and B[2]=='X' or B[0]=='O' and B[1]=='O' and B[2]=='O':
        return "Someone won"
    if B[4]=='X' and B[5]=='X' and B[6]=='X' or B[4]=='O' and B[5]=='O' and B[6]=='O':
        return "Someone won"
    if B[7]=='X' and B[8]=='X' and B[9]=='X' or B[7]=='O' and B[8]=='O' and B[9]=='O':
        return "Someone won"
    if B[0]=='X' and B[3]=='X' and B[6]=='X' or B[0]=='O' and B[3]=='O' and B[6]=='O':
        return "Someone won"        
    if B[1]=='X' and B[4]=='X' and B[7]=='X' or B[1]=='O' and B[4]=='O' and B[7]=='O':
        return "Someone won"
    if B[2]=='X' and B[5]=='X' and B[8]=='X' or B[2]=='O' and B[5]=='O' and B[8]=='O':
        return "Someone won"
    if B[0]=='X' and B[4]=='X' and B[8]=='X' or B[0]=='O' and B[4]=='O' and B[8]=='O':
        return "Someone won"
    if B[2]=='X' and B[4]=='X' and B[6]=='X' or  B[2]=='O' and B[4]=='O' and B[6]=='O':
        return "Someone won"           

check=check_win()
if check =="Someone won":
    print("Someone Won")
else:
    print("Its a Draw")
