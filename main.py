import mymath 

while True:
      print("Choose an operation.")
      print("1.Factorial")
      print("2.Check Prime")
      print("3.Reverse Number")
      print("4.Exit")
    
      choice= int(input("Enter choice:"))

      if choice==1:
        n= int(input("Enter an integer:"))
        print("Factorial:",mymath.factorial(n))
      elif choice==2:
         n=int(input("Enter an integer:"))
         if mymath.is_prime(n):
            print(f"{n} is a prime number.")
         else:
              print(f"{n} is not a prime number.")
      elif choice==3:
        num= int(input("Enter an integer:"))
        print("Reversed number:",mymath.reverse_number(num))
      elif choice==4:
        print("Exiting the program")
        break
      else:
        print("Invalid choice.")
    