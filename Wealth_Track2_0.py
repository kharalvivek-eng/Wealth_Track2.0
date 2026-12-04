import os
import sqlite3

os.chdir(os.path.dirname(os.path.abspath(__file__)))

connection = sqlite3.connect("wealth.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT,
               amount REAL,
               transaction_type TEXT,
               category TEXT,
               date TEXT
)""")

class Transaction:
    next_id = 1
    def __init__(self, title, amount, transaction_type, category, date):
        self.id = Transaction.next_id
        Transaction.next_id += 1
        self.title = title
        self.amount = amount
        self.transaction_type = transaction_type
        self.category = category
        self.date = date

    def __str__(self):
        return f"{self.id}|{self.title}|{self.amount}|{self.transaction_type}|{self.category}|{self.date}"
    
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self, amount):
        if amount <= 0:
            raise ValueError("Invalid!")
        self._amount = amount
   
    @property
    def transaction_type(self):
        return self._transaction_type
    
    @transaction_type.setter
    def transaction_type(self,transaction_type):
        if transaction_type not in ["Expense", "Income"]:
            raise ValueError("Invalid input. Enter [Expense or Income].")
        self._transaction_type = transaction_type

def main():
    while  True:
      print("\n=== WealthTrack ===")
      print('''
           1. Add transaction
           2. View transactions
           3. Financial summary
           4. Update transaction
           5. Delete transaction
           6. Exit
''')  
      try:
         choice = int(input("Choose [1, 2, etc.]: "))
      except ValueError:
          print("Enter an integer!")
          choice = int(input("Choose [1, 2, etc.]: "))
          
      if choice == 1:
        get_info()
        

      elif choice == 2:
          
          cursor.execute("""
SELECT id, title, amount, transaction_type, category, date 
FROM transactions""")
          
          connections = cursor.fetchall()

          if not connections:
              print("Not found!")
            
          else:
              for i in connections:
                print(f"ID: {i[0]} ")
                print(f"TITLE: {i[1]}")
                print(f"Amount: $ {i[2]}")
                print(f"Transaction type: {i[3]}")
                print(f"Category: {i[4]}")
                print(f"Date: {i[5]}")

      elif choice == 3:
          
          income, expenses , balance = calculate_balance()
          print(f"Income: {income}")
          print(f"Expenses: -{expenses}")
          print(f"Balance: ${balance}")
           
      elif choice == 4:
          
        update_transaction()

      elif choice == 5:
          
        delete_transaction()
        

      elif choice == 6:
          
          print("Thanks!")
          break

def get_info():
      
      title  = input("Enter the title: ")

      try:
         amount = float(input("Enter the amount: "))
      except ValueError:
          print("Enter a number.")
          amount = float(input("Enter the amount: "))

      transaction_type = input("Enter the transaction type: ")

      if transaction_type not in ["Income", "Expense"]:
            print("Please enter Income or Expense!")
            transaction_type = input("Enter the transaction type again: ")

      category = input("Enter the category: ")

      date = input("Enter the date [year-month-day]: ")

      transaction = Transaction(title,amount,transaction_type,category,date)

      cursor.execute("""
INSERT INTO transactions (title, amount, transaction_type, category, date)
VALUES (?, ?, ?, ?, ?)""",(title, amount, transaction_type, category, date))
      
      connection.commit()

      return transaction

def calculate_balance():

    total_income = 0
    total_expenses = 0

    cursor.execute("""
SELECT id, title, amount, transaction_type, category, date 
FROM transactions""")
          
    connections = cursor.fetchall()

    for item in connections:
       if item[3] == "Income":
            total_income += item[2]

       elif item[3] == "Expense":
            total_expenses += item[2]

       else:
            print("Something went wrong. Please try again!")

    balance = total_income - total_expenses
    return total_income,total_expenses,balance

def update_transaction():

    cursor.execute("""
SELECT id, title, amount, transaction_type, category, date 
FROM transactions""")
          
    connections = cursor.fetchall()

    if not connections:
              print("Not found!")
              return
    else:
         for i in connections:
              print(f"ID: {i[0]} ")
              print(f"TITLE: {i[1]}")
              print(f"Amount: $ {i[2]}")
              print(f"Transaction type: {i[3]}")
              print(f"Category: {i[4]}")
              print(f"Date: {i[5]}")
    
    while True:
        try:
           id = int(input("Enter your ID: "))
       
           if id <=0:
              print("INVALID ID: MUST BE GREATER THAN 0")
              continue
           break
      
        except ValueError:
            print("NUMBERS ONLY!")
            continue
   
    while True:
       chg = input("Which information do you want to change? ")

    
       if chg not in["title", "amount", "transaction_type", "category", "date"]:
            print("INVALID INPUT! [title, amount, transaction_type, category, date]")
            continue
       break
    
    
    chs = input("Enter the new value: ")
     
    if chg == "amount":
         try:
            chs = float(chs)
         except ValueError:
             print("Enter a valid number!")
             return
         
         if chs <= 0:
             print("The amount must be greater than zero!")
             return
    
         
    else:
         chs = chs
          

    if chg == "transaction_type":
        if chs not in ["Income", "Expense"]:
            print("Please enter Income or Expense!")
            return 
        
    cursor.execute(f"""
UPDATE transactions
SET {chg}  = ?          
WHERE id = ? """,(chs, id))
         
    if cursor.rowcount == 0:
       print("Not found!")
    else:
       print("Successfully updated!")

    connection.commit()

                
def delete_transaction():

      
    cursor.execute("""
SELECT id, title, amount, transaction_type, category, date 
FROM transactions""")
          
    connections = cursor.fetchall()

    if not connections:
              print("Not found!")
              return
    
    else:
        for i in connections:
              print(f"ID: {i[0]} ")
              print(f"TITLE: {i[1]}")
              print(f"Amount: $ {i[2]}")
              print(f"Transaction type: {i[3]}")
              print(f"Category: {i[4]}")
              print(f"Date: {i[5]}")
    
    while True:
        try:
           id = int(input("Enter your ID: "))
       
           if id <=0:
              print("INVALID ID: MUST BE GREATER THAN 0")
              continue
           break
      
        except ValueError:
            print("NUMBERS ONLY!")
            continue
    
    cursor.execute("""
DELETE FROM transactions
WHERE id = ? """, (id,))
             
    if cursor.rowcount == 0:
       print("Not found!")
    else:
       print("Successfully deleted!")

    connection.commit()
    
if __name__ == "__main__":
    main()
