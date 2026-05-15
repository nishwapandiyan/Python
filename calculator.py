import mysql.connector
from tabulate import tabulate

mydb = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',
    database = 'db'
)

cursor = mydb.cursor()
def Calculate():
        num1 = int(input("Enter Number-1:"))
        operator = input("Enter the Operator('+,-,*,/'):")
        num2 = int(input("Enter Number-2:"))
        
        match(operator):
            case '+':
                result = num1+num2
            case '-':
                result = num1-num2
            case '*':
                result = num1*num2
            case '/':
                if num2 == 0:
                    print("Not Divisible by Zero")
                    return
                result = num1/num2
            case _:
                print("Enter valid operator")     
                return 
        
        query = "insert into calculator(num1,operator,num2,result) values(%s,%s,%s,%s)"
        values = (num1,operator,num2,str(result))
        
        cursor.execute(query,values)
        mydb.commit()
        
        print("Data Stored in Database")
        
        
def delete_cal():        
        cursor.execute("truncate table calculator")
        print("Table Deleted")
        mydb.commit()
        

def show_cal():        
    cursor.execute("select * from calculator")
    row = cursor.fetchall()
    print(tabulate(row,headers=["SNO","NUMBER1","OP","NUMBER2","RESULT"],tablefmt='grid'))

while True:
     print("=" * 80)
     print("1.Calculate")
     print("2.Show table")
     print("3.Delete table")
     print("4.Exit")
     print("=" * 80)
     choice = int(input("Enter your choice:"))

     match(choice):
          case 1:
               Calculate()
          case 2:
               show_cal()
          case 3:
               delete_cal()
          case 4:
               break     
          case _:
               print("*" * 20,"Invalid Option","*" * 20)               

cursor.close()    
mydb.close()