import sys
def salary(amt):

    bonus = amt * 10 /100

    finalsalary = bonus + amt

    return bonus,finalsalary

if __name__ == "__main__":

  name=sys.argv[1]
  amt = int(sys.argv[2])

  bonus , finalsalary = salary(amt)
  
  print("name is",name)
  print("salary is",amt)
  print("bonus is",bonus)
  print("total salary",finalsalary)
  