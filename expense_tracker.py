from datetime import date 
import calendar

ch = int(input("Select a choice: \n1. Enter your expense \n2. Check total amount left \n"))
e = True
t = 5000
expense_sum = 0


if ch==1:
    file = open("expense.txt","r")
    m = int(input("Enter month: "))
    c = calendar.month_name[m]
    lines = file.readlines()
    found = False

    for i in range(len(lines)):
        if lines[i].strip() == c:
            found = True
    
            while e:        
                d = int(input("Enter date: "))        
                try:
                    n = date(2026, m, d)              
                except ValueError:
                    print("Invalid date")
                    break

                for j in range(i+1,len(lines)):
                    if lines[j].startswith("Total:"):
                        t = int(lines[j].strip().split(":")[1])
                        break
                
                s = int(input("Enter your expense: "))
                
                for j in range(i+1,len(lines)):
                    if lines[j].startswith("Total:"):
                        expense_sum = s
                        t -= expense_sum
                        file = open("expense.txt","w")
                        lines.insert(j, str(n)+" : "+str(s)+"\n")
                        lines[j+1] = "Total:" + str(t) + "\n"
                        file.writelines(lines)
                        file.close()
                        break
                        
                out = input("Enter Y if want to exit or N to continue : ")

                if out=='Y':
                    print("Total amount left is ",t)
                    e=False
                else:
                    e=True
            break
        


    if not found:
        file=open("expense.txt",'a')
        file.write(c+"\n")
        while e==True:        
            d = int(input("Enter date: "))        
            try:
                n = date(2026, m, d)              
                file.write(str(n)+" : ")
            except ValueError:
                print("Invalid date")
                break
            
            s = int(input("Enter your expense: "))
            file.write(str(s)+"\n")
            expense_sum +=s
            out = input("Enter Y if want to exit or N to continue : ")

            if out=='Y':
                t -= expense_sum
                print("Total amount left is ",t)
                e=False
            else:
                e=True
        file.write("Total" + ":" + str(t) + '\n\n\n')


elif ch==2:

    month_no = int(input("Enter your month number: "))
    cname = calendar.month_name[month_no]
    file = open("expense.txt",'r')
    lines = file.readlines()
    n = len(lines)

    found = False

    for i in range(n):
        if lines[i].strip()==cname:
            found = True
            print(cname)

            for j in range(i+1,n):
                if found and lines[j].startswith("Total:"):
                    print(lines[j].strip().split(":")[1])
                    break
            break
    
    if not found:
        print("No data found for this month!")


else:
    print("Please enter correct choice!")




