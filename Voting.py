Candi1 = 0
Candi2 = 0
Voters = int(input("Enter number of Voters"))
print("Enter A/a for Candidate 1 or B/b for Candidate 2")
print(input("Press Enter to start Voting"))
for i in range(Voters):
  Vote = input("Choose your vote")
if Candi1 == "A" or "a":
  Candi1 += 1
elif Candi2 == "B" or "b":
  Candi2 += 1
else:
  print("Invalid Vote")
if Candi1 > Candi2:
  print("Candidate 1 wins")
else:
  print("Candidate 2 wins")
