#take user oinput make program to convert celsius to fahrenheit and vice versa

def prog1():                                                                #create program 1
    
    c = float(input("enter temperature in fahrenheit: "))
    print(("temperature in celsius is: ",(c - 32) * 5/9) )

def prog2():                                                                #create program 2

    F = float(input("enter temperature in celsius: ")) 
    print("temperature in fahrenheit is: ",(F * 9/5) + 32) 

while True:
 #creating a user input choice to run the specific program 
    
    choice = input(" enter: F for faherenheit to celsius and C for celsius to faherenhit")

    if choice == "":
        print("exited from the program") 
    
    elif choice == "F":
        #calls the prog 1 to run
        prog1()
        break
    elif choice == "C":
        #calls the prog 2 to run 
        prog2()
        break
    else:
        #use when both the prog did'nt run
        print("invalid input type enter  'F' or 'C', or type 'entere' for exit")