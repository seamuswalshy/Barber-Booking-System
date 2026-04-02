import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3
import random
from tkcalendar import Calendar
import datetime

def create_database():

    conn = sqlite3.connect("barbershop_bookings.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS bookings(
              
              bookingID TEXT PRIMARY KEY,
              customerID TEXT,
              workerID TEXT,
              serviceID TEXT,
              date DATE,
              time TIME,
              FOREIGN KEY(customerID) REFERENCES customers(customerID),
              FOREIGN KEY(workerID) REFERENCES staff(workerID),
              FOREIGN KEY(serviceID) REFERENCES services(serviceID)

              
                )""")

    c.execute("""CREATE TABLE IF NOT EXISTS rota(
              
              availabilityID TEXT PRIMARY KEY,
              workerID TEXT,
              date DATE,
              startTime TIME,
              endTime TIME,
              FOREIGN KEY(workerID) REFERENCES staff(workerID)

              )""")

    c.execute("""CREATE TABLE IF NOT EXISTS customers (
                customerID TEXT PRIMARY KEY,
                first_name TEXT,
                Surname TEXT,
                email TEXT,
                phone INTEGER,
                password TEXT
            )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS job_types (
              
            typeID TEXT PRIMARY KEY,
            job_role TEXT,
            job_description TEXT
            )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS staff(
              
              workerID TEXT PRIMARY KEY,
              firstname TEXT,
              surname TEXT,
              phone_number INTEGER,
              email TEXT,
              password TEXT,
              typeID TEXT,
              FOREIGN KEY (typeID) REFERENCES job_types(typeID)
               )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS services(
              
              serviceID TEXT PRIMARY KEY,
              service_name TEXT,
              service_description TEXT,
              service_price REAL,
              service_duration INTEGER
              )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS payments(
              
              paymentID TEXT PRIMARY KEY,
              bookingID TEXT, 
              paid BOOLEAN,
              amount_due FLOAT,  
              date_paid DATE,     
              FOREIGN KEY (bookingID) REFERENCES bookings(bookingID)
               )""")

    

    c.execute("""CREATE TABLE IF NOT EXISTS holidays(
              
              holidayID TEXT PRIMARY KEY,
              workerID TEXT,
              reason TEXT,  
              approved BOOLEAN,
              date DATE,     
              FOREIGN KEY(workerID) REFERENCES staff(workerID)
               )""")
    
    
    conn.commit()
    conn.close()
    
def customer_login():

    def submit():

        
        email_password_array = []

        # Bubble sort function
        def bubble_sort(arr):
            n = len(arr)
            for i in range(n):
                for j in range(0, n-i-1):
                    if arr[j][0].lower() > arr[j+1][0].lower():  # Comparing emails as strings
                        arr[j], arr[j+1] = arr[j+1], arr[j]

        def binary_search(arr, low, high, x):
            # Check base case
            if high >= low:
                mid = (high + low) // 2

                # If element is present at the middle itself
                if arr[mid][0] == x:
                    return mid

                # If element is smaller than mid, then it can only
                # be present in left subarray
                elif arr[mid][0] > x:
                    return binary_search(arr, low, mid - 1, x)

                # Else the element can only be present in right subarray
                else:
                    return binary_search(arr, mid + 1, high, x)
            else:
                # Element is not present in array
                return -1
            
        def search_email(email, arr):
            result = binary_search(arr, 0, len(arr) - 1, email)
            return result if result != -1 else None
        

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT email, password FROM customers")
        rows = c.fetchall()
        conn.close()

        # Convert fetched data to list of lists
        email_password_array = [list(row) for row in rows]

        # Sorting using bubble sort
        bubble_sort(email_password_array)

        

        # Searching for the email
        email_index = search_email(entry_email.get(), email_password_array)

        

        if email_index is not None and 0 <= email_index < len(email_password_array):
            if email_password_array[email_index][1] == entry_password.get():
                messagebox.showinfo("Login Successful", "Welcome to the customer menu!")
                customer_menu()
            else:
                messagebox.showerror("Login Failed", "Incorrect password!")
        else:
            messagebox.showerror("Login Failed", "Email not found!")
            
    def AddCustomer():
            
            ############## ADD CUSTOMER ######################################
            
            customer_login.withdraw()# removes customer login screen



            def submit():

                # Presence check for firstname
                if not entry_firstname.get(): # checks to ensure there has been date input to entry_firstname
                    messagebox.showerror("Error", "Please enter your firstname.") # if data isnt entered, this displays message
                    return #returns user from submit subroutin

                # Presence check for surname
                if not entry_surname.get():
                    messagebox.showerror("Error", "Please enter your surname.")
                    return

                # format check for email
                if "@" not in entry_email.get(): #checks to ensure entry_email contains a @
                    messagebox.showerror("Error", "Please enter a valid email address.")
                    return

                # Unique email check
                conn = sqlite3.connect("barbershop_bookings.db") #connects to database
                c = conn.cursor() #creates cursor
                c.execute("SELECT COUNT(*) FROM customers WHERE email=?", (entry_email.get(),))
                if c.fetchone()[0] > 0:
                    messagebox.showerror("Error", "Email already exists. Please use a different email.")
                    conn.close()
                    return
                

                # Phone number format check
                phone_number = entry_phone.get() #stores entry in variable
                if len(phone_number) != 11 or not phone_number.startswith('07'): # ensures phone number is 11 numbers long and begins with 07
                    messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                    return

            # Verification check for password
                if entry_password.get() != entry_password2.get(): #ensures that both password entrys match
                    messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                    return
                


                #ID Generation            
                while True: 

                    number_combo=("") # creataes empty variable

                    for i in range(1,5):# begins for loop to add numbers to number combo

                        number=str(random.randrange(0,9))# produces random number
                        number_combo=str(number_combo+number)#adds number to number combo

                    customerID=("C"+(number_combo)) # adds "C" to begin of ID

                    c.execute("SELECT COUNT(*) FROM customers WHERE customerID=?", (customerID,)) # checks to ensure ID doesnt already exist
                    if c.fetchone()[0] == 0:
                        break 
            
                messagebox.showinfo("Submitted", f"Data Submitted:\nFirstname: {entry_firstname.get()}\nSurname: {entry_surname.get()}\nEmail: {entry_email.get()}\nPhone: {entry_phone.get()}\nPassword: {entry_password.get()} \n Your CustomerID is:{customerID}") #confirms what data has been submitted by user



                c.execute("INSERT INTO customers VALUES (:customerID,:entry_firstname, :entry_surname, :entry_email, :entry_phone, :entry_password)", #inserts all data into customers
                    { 
                            "customerID":customerID, 
                            "entry_firstname":entry_firstname.get(), 
                            "entry_surname":entry_surname.get(),
                            "entry_email":entry_email.get(),
                            "entry_phone":entry_phone.get(),
                            "entry_password":entry_password.get()

                            })

                conn.commit() #commits chages

                conn.close() #closes connection to database


                #removes input from all entrys
                entry_firstname.delete(0, tk.END)
                entry_surname.delete(0, tk.END)
                entry_email.delete(0, tk.END)
                entry_phone.delete(0, tk.END)
                entry_password.delete(0,tk.END)
                entry_password2.delete(0,tk.END)

            add_customer = tk.Toplevel() # creates window add_customer
            add_customer.title("Adding customer")# titles window
            add_customer.config(bg="lightblue") #makes window lightblue

            frame = tk.Frame(add_customer,bg="lightblue") # creates frame
            frame.grid(row=0,column=0,padx=20, pady=20) #place frame

            lbl_title=tk.Label(frame,text="Add Customer",bg="lightblue") # creates label "add customer"
            lbl_title.grid(row=0,column=1) # places label

            lbl_firstname=tk.Label(frame,text="firstname:",bg="lightblue") #creates label  "first name"
            entry_firstname=tk.Entry(frame)
            lbl_firstname.grid(row=1,column=0)
            entry_firstname.grid(row=1,column=1) #creates entry for firstname

            lbl_surname=tk.Label(frame,text="surname:",bg="lightblue") # creates label for surname
            entry_surname=tk.Entry(frame)
            lbl_surname.grid(row=2,column=0)
            entry_surname.grid(row=2,column=1,)#creataes entry for surname


            lbl_email=tk.Label(frame,text="Email:",bg="lightblue")#creates label for email
            entry_email=tk.Entry(frame)
            lbl_email.grid(row=3,column=0)
            entry_email.grid(row=3,column=1)#creates entry for email


            lbl_phone=tk.Label(frame,text="Phone Number:",bg="lightblue")#creates label for phone number
            entry_phone=tk.Entry(frame)
            lbl_phone.grid(row=4,column=0)
            entry_phone.grid(row=4,column=1) #creates entry for phone number

            lbl_password=tk.Label(frame,text="Password:",bg="lightblue")#create label for password
            entry_password=tk.Entry(frame)
            lbl_password.grid(row=5,column=0)
            entry_password.grid(row=5,column=1) #creates entry for password

            lbl_password2=tk.Label(frame,text="Re-enter Password:",bg="lightblue")#creates label for re entering password
            lbl_password2.grid(row=6,column=0)
            entry_password2=Entry(frame)
            entry_password2.grid(row=6,column=1)#created entry for double entry password

            btn_submit = ttk.Button(frame, text="Submit", command=submit) # creates button that once clicked, call submit subroutine
            btn_submit.grid(row=7,column=1)

            btn_back=ttk.Button(frame,text="Back",command=lambda:[add_customer.destroy(),customer_login.deiconify()],style='Red.TButton') #creates button that takes user back to custoemr login
            btn_back.grid(row=8,column=1)

    main_menu.withdraw()

    customer_login=tk.Toplevel()
    customer_login.title("Customer Login")
    customer_login.config(bg="lightblue")

    frame=Frame(customer_login,bg="lightblue")
    frame.grid(row=0,column=0,pady=20,padx=20)

    lbl_title=Label(frame,text="Customer Login",bg="lightblue")
    lbl_title.grid(row=0,column=1)

    lbl_email=Label(frame,text="Email:",bg="lightblue")
    lbl_email.grid(row=1,column=0)
    entry_email=Entry(frame)
    entry_email.grid(row=1,column=1)

    lbl_password=Label(frame,text="password:",bg="lightblue")
    lbl_password.grid(row=2,column=0)
    entry_password=Entry(frame)
    entry_password.grid(row=2,column=1)

    btn_submit=ttk.Button(frame,text="Submit",command=submit)
    btn_submit.grid(row=3,column=1)

    btn_create=ttk.Button(frame,text="create account",command=AddCustomer)
    btn_create.grid(row=4,column=1)

    btn_back=ttk.Button(frame,text="back",command=lambda:[customer_login.destroy(),main_menu.deiconify()],style='Red.TButton')
    btn_back.grid(row=5,column=1)

    def customer_menu():
        email=entry_email.get()

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()

        c.execute("SELECT customerID FROM customers WHERE email = ? ", (email, ))
        customerID = c.fetchone()
        customerID = customerID[0]          

        

        customer_login.withdraw()

        def create_booking():

            def submit():


                if not (click_worker.get() and click_date.get() and click_time.get() and click_service.get()):
                    messagebox.showerror("Error", "Please fill in all fields.")
                    return

                # Check if date, time, and service are not left as default values
                if click_date.get() == "Select Date" or click_time.get() == "Select Time" or click_service.get() == "Select Service":
                    messagebox.showerror("Error", "Please select valid options for date, time, and service.")
                    return


                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                bookingID=("B"+(number_combo))
                


                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                paymentID=("P"+(number_combo))
                
                conn=sqlite3.connect("barbershop_bookings.db")

                c=conn.cursor()



                service=click_service.get()


                selected_service, price_str = service.split(" - $")
                selected_price = float(price_str)
                

                selected_worker = click_worker.get()

                selected_first_name, selected_last_name = selected_worker.split(' ')

                c.execute("SELECT serviceID FROM services WHERE service_name = ? ", (selected_service,))
                result = c.fetchone()    
                

                serviceID = result[0]
                print(serviceID)

                c.execute("SELECT workerID FROM staff WHERE firstname = ? AND surname = ?", (selected_first_name, selected_last_name))
                result = c.fetchone()          

                workerID = result[0]
                

                c.execute("INSERT INTO bookings VALUES (:bookingID, :customerID, :workerID, :serviceID, :date, :time)",
              {
                  "bookingID": bookingID,
                  "customerID": customerID,
                  "workerID": workerID,
                  "serviceID": serviceID,
                  "date": click_date.get(),
                  "time": click_time.get()
              })
                

                    # Inserting data into payment4 table
                c.execute("INSERT INTO payments VALUES (:paymentID, :bookingID, :paid, :amount_due, :date_paid)",
              {
                  "paymentID": paymentID,
                  "bookingID": bookingID,
                  "paid": False,
                  "amount_due": selected_price,
                  "date_paid": click_date.get()
              })
                


                
                conn.commit()

                conn.close()

                messagebox.showinfo("success", "Booking has been made.")



            def update_dates(*args):

                
                selected_worker = click_worker.get()
                selected_first_name, selected_last_name = selected_worker.split(' ')
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("""
                        SELECT r.date 
                        FROM rota r
                        JOIN staff s ON r.workerID = s.workerID
                        WHERE s.firstname = ? AND s.surname = ?
                """, (selected_first_name, selected_last_name))
                dates = c.fetchall()

                conn.close()
            
                drop_date['menu'].delete(0, 'end')
                    
                for date in dates:
                    drop_date['menu'].add_command(label=date, command=tk._setit(click_date, date))

            customer_menu.withdraw()

            create_booking = tk.Toplevel()
            create_booking.title("Make Booking")
            create_booking.config(bg="lightblue")
            
            frame = tk.Frame(create_booking,bg="lightblue")
            frame.grid(row=0, column=0, padx=20, pady=20)
            
            lbl_booking = tk.Label(frame, text="Create booking",bg="lightblue",font=16)
            lbl_booking.grid(row=0, column=0,pady=10,columnspan=2)
            
            
            
            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT firstname, surname FROM staff WHERE typeID IN ('T002', 'T003')")
            worker_names = [f"{record[0]} {record[1]}" for record in c.fetchall()]
            conn.close()

            lbl_worker=Label(frame,text="Worker:",bg="lightblue")
            lbl_worker.grid(row=1,column=0)

            click_worker = StringVar()

            drop_worker = ttk.OptionMenu(frame, click_worker, click_worker.get(), *worker_names, command=update_dates,style="White.TButton")
            drop_worker.grid(row=1, column=1)
            
            lbl_date=Label(frame,text="date:",bg="lightblue")
            lbl_date.grid(row=2,column=0)

            click_date = StringVar()
            drop_date = ttk.OptionMenu(frame, click_date, click_date.get(), [],style="White.TButton")
            drop_date.grid(row=2, column=1)

            times = []
            start_time = datetime.time(9, 0)  # Start time
            end_time = datetime.time(16, 0)   # End time

            # Generate time slots every 15 minutes
            current_time = start_time
            while current_time <= end_time:
                times.append(current_time.strftime("%H:%M"))  # Format as HH:MM
                current_time = (datetime.datetime.combine(datetime.date(1, 1, 1), current_time) + datetime.timedelta(minutes=15)).time()

            lbl_time=Label(frame,text="Time:",bg="lightblue")
            lbl_time.grid(row=3,column=0)

            click_time = StringVar()
            
            drop_time = ttk.OptionMenu(frame, click_time, click_time.get(), *times,  style="White.TButton")
            drop_time.grid(row=3, column=1)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT service_name, service_price FROM services")
            services = c.fetchall()
            conn.close()

            lbl_service=Label(frame,text="service:",bg="lightblue")
            lbl_service.grid(row=4,column=0)

            service_options = [f"{service[0]} - ${service[1]}" for service in services]
            click_service = StringVar()
            
            drop_service = ttk.OptionMenu(frame, click_service, click_service.get(), *service_options,style="White.TButton")
            drop_service.grid(row=4, column=1)
            
            btn_submit = ttk.Button(frame, text="Submit",command=submit)
            btn_submit.grid(row=5, column=1)
            
            btn_back = ttk.Button(frame, text="back", command=lambda: [create_booking.destroy(), customer_menu.deiconify()],style="Red.TButton")
            btn_back.grid(row=6, column=1)
       
        def details():

            def edit():

    
                def update_details():

                    if not entry_first_name.get(): # checks to ensure there has been date input to entry_firstname
                        messagebox.showerror("Error", "Please enter your firstname.") # if data isnt entered, this displays message
                        return #returns user from submit subroutin

                    # Presence check for surname
                    if not entry_surname.get():
                        messagebox.showerror("Error", "Please enter your surname.")
                        return

                    # format check for email
                    if "@" not in entry_email.get(): #checks to ensure entry_email contains a @
                        messagebox.showerror("Error", "Please enter a valid email address.")
                        return
                    

                    # Phone number format check
                    phone_number = entry_phone.get() #stores entry in variable
                    if len(phone_number) != 11 or not phone_number.startswith('07'): # ensures phone number is 11 numbers long and begins with 07
                        messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                        return

                # Verification check for password
                    if entry_password.get() != entry_password2.get(): #ensures that both password entrys match
                        messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                        return


                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()

                    c.execute("""
                            UPDATE customers 
                            SET first_name = :first_name, 
                                Surname = :surname, 
                                email = :email, 
                                phone = :phone, 
                                password = :password 
                            WHERE customerID = :customerID
                        """, {
                            'first_name': entry_first_name.get(),
                            'surname': entry_surname.get(),
                            'email': entry_email.get(),
                            'phone': entry_phone.get(),
                            'password': entry_password.get(),
                            'customerID': customerID
                        })

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Details updated successfully")

                    btn_update.config(text="edit",command =edit)

                    entry_first_name.config(state="disabled")
                    entry_surname.config(state="disabled")
                    entry_email.config(state="disabled")
                    entry_phone.config(state="disabled")
                    entry_password.config(state="disabled")
                    
            
                entry_first_name.config(state="normal")
                entry_surname.config(state="normal")
                entry_email.config(state="normal")
                entry_phone.config(state="normal")
                entry_password.config(state="normal")

                btn_update.config(text="update",command=update_details)
                
                

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            c.execute("SELECT * FROM customers WHERE customerID=?", (customerID,))
            customer_details = c.fetchone()

            conn.commit()

            conn.close()
                
            customer_menu.withdraw()

            view_details=tk.Toplevel()
            view_details.title("Customer Details")
            view_details.config(bg="lightblue")

            frame=tk.Frame(view_details,bg="lightblue")
            frame.grid(row=0,column=0,padx=20,pady=20)

            lbl_details=tk.Label(frame,text="Customer Details",bg="lightblue",font=16)
            lbl_details.grid(row=0,column=1)
                

            lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
            lbl_first_name.grid(row=2, column=0)
            entry_first_name = tk.Entry(frame)
            entry_first_name.grid(row=2, column=1)
            entry_first_name.insert(0, customer_details[1])
            entry_first_name.config(state="disabled")  

            lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
            lbl_surname.grid(row=3, column=0)
            entry_surname = tk.Entry(frame)
            entry_surname.grid(row=3, column=1)
            entry_surname.insert(0, customer_details[2])
            entry_surname.config(state="disabled")  

            lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
            lbl_email.grid(row=4, column=0)
            entry_email = tk.Entry(frame)
            entry_email.grid(row=4, column=1)
            entry_email.insert(0, customer_details[3])
            entry_email.config(state="disabled")  

            lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
            lbl_phone.grid(row=5, column=0)
            entry_phone = tk.Entry(frame)
            entry_phone.grid(row=5, column=1)
            entry_phone.insert(0, customer_details[4])
            entry_phone.config(state="disabled")  

            lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
            lbl_password.grid(row=6, column=0)
            entry_password = tk.Entry(frame)
            entry_password.grid(row=6, column=1)
            entry_password.insert(0, customer_details[5])
            entry_password.config(state="disabled")  

            lbl_password2 = tk.Label(frame, text="Re-Enter Password:",bg="lightblue")
            lbl_password2.grid(row=7, column=0)
            entry_password2=tk.Entry(frame)
            entry_password2.grid(row=7, column=1)


            btn_update = ttk.Button(frame, text="edit", command=edit)
            btn_update.grid(row=8, column=1)

            btn_back=ttk.Button(frame,text="back",command=lambda:[view_details.destroy(),customer_menu.deiconify()],style="Red.TButton")
            btn_back.grid(row=9,column=1)

        def booking_details():

        
            customer_menu.withdraw()
            
            entry_widgets = []
            cancel_buttons = []
            
                
            # Fetch all bookings associated with the current customer
            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT * FROM bookings WHERE customerID=?", (customerID,))
            records = c.fetchall()
            conn.close()

            amount = len(records)




            # Display all bookings in a Toplevel window
            bookings = tk.Toplevel()
            bookings.title("All Bookings")
            bookings.config(bg="lightblue")

            frame = tk.Frame(bookings,bg="lightblue")
            frame.grid(row=0, column=0,pady=20,padx=20)

            if not records:
                
                lbl_no_requests = tk.Label(frame, text="No bookings made.", bg="lightblue")
                lbl_no_requests.grid(row=2, column=1, columnspan=5, pady=3)
                btn_back=ttk.Button(frame,text="back",command=lambda:[bookings.destroy(),customer_menu.deiconify()],style='Red.TButton')
                btn_back.grid(row=3,column=1)
                return

            lbl_title = tk.Label(frame, text="All Bookings",font=16,bg="lightblue")
            lbl_title.grid(row=0, column=3)

            lbl_bookingID=Label(frame,text="Booking ID",bg="lightblue")
            lbl_bookingID.grid(row=1,column=1)

            lbl_customerID=Label(frame,text="customer ID",bg="lightblue")
            lbl_customerID.grid(row=1,column=2)

            lbl_serviceID=Label(frame,text="Service ID",bg="lightblue")
            lbl_serviceID.grid(row=1,column=3)

            lbl_workerID=Label(frame,text="workerID",bg="lightblue")
            lbl_workerID.grid(row=1,column=4)

            lbl_date=Label(frame,text="date",bg="lightblue")
            lbl_date.grid(row=1,column=5)


            lbl_time=Label(frame,text="time",bg="lightblue")  
            lbl_time.grid(row=1,column=6)  

        

            

            # Display each booking in a separate row
            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                cancel_button = ttk.Button(frame, text="Cancel", command=lambda idx=i: cancel_booking(idx),style='Red.TButton')
                cancel_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                cancel_buttons.append(cancel_button)

                entry_widgets.append(entry_widgets_row)
            
            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)

            



            conn.close()

            btn_back=ttk.Button(frame,text="back",command=lambda:[bookings.destroy(),customer_menu.deiconify()],style='Red.TButton')
            btn_back.grid(row=(amount+2),column=3)

            def cancel_booking(index):

                confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to Decline this holiday request?")
                if confirmation:

                    booking_id = records[index][0]
                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()
                    c.execute("DELETE FROM bookings WHERE bookingID = ?", (booking_id,))
                    c.execute("DELETE FROM payments WHERE bookingID=?",(booking_id,))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("decline","Booking Has been Cancelled")
                    

                    bookings.destroy()
                    booking_details()

        def reciept():

            customer_menu.withdraw()

            reciepts=tk.Toplevel()
            reciepts.title("reciepts")
            reciepts.config(bg="lightblue")

            frame=Frame(reciepts,bg="lightblue")
            frame.grid(row=0,column=0,pady=20,padx=20)

            lbl_reciepts=Label(frame,text="Reciepts",bg="lightblue",font=16)
            lbl_reciepts.grid(row=0,column=3)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("""
                SELECT payments.* FROM payments
                JOIN bookings ON payments.bookingID = bookings.bookingID
                WHERE payments.paid = 1 AND bookings.customerID = ?
            """, (customerID,))
            records = c.fetchall()
            conn.close()

            amount = len(records)

            if not records:
                
                lbl_no_requests = tk.Label(frame, text="No previous bookings", bg="lightblue")
                lbl_no_requests.grid(row=2, column=1, columnspan=5, pady=3)
                return
            
            lbl_paymentID=Label(frame,text="paymentID",bg="lightblue")
            lbl_paymentID.grid(row=1,column=1)

            lbl_bookingID=Label(frame,text="bookingID",bg="lightblue")
            lbl_bookingID.grid(row=1,column=2)

            lbl_paid=Label(frame,text="Paid?",bg="lightblue")
            lbl_paid.grid(row=1,column=3)

            lbl_amount=Label(frame,text="amount",bg="lightblue")
            lbl_amount.grid(row=1,column=4)

            lbl_paid=Label(frame,text="date Paid",bg="lightblue")
            lbl_paid.grid(row=1,column=5)
        
            entry_widgets = []

            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)

            btn_back=ttk.Button(frame,text="back",command=lambda:[reciepts.destroy(),customer_menu.deiconify()],style='Red.TButton')
            btn_back.grid(row=(amount+2),column=3)


            

        main_menu.withdraw()

        customer_menu=tk.Toplevel()
        customer_menu.title("Customer menu")
        customer_menu.config(bg="lightblue")

        frame=tk.Frame(customer_menu,bg="lightblue")
        frame.grid(row=0,column=0,padx=20,pady=20)

        lbl_customer_menu=tk.Label(frame,text="Customer menu",font=13,bg="lightblue")
        lbl_customer_menu.grid(row=0,column=0,columnspan=2,pady=5)

        btn_details=ttk.Button(frame,text="Account Details",command=details)
        btn_details.grid(row=1,column=0,ipady=20,ipadx=20,pady=5,padx=5)

        btn_make_booking=ttk.Button(frame,text="Make Booking",command=create_booking)
        btn_make_booking.grid(row=1,column=1,ipadx=20,ipady=20,pady=5,padx=5)

        btn_view_bookings=ttk.Button(frame,text="View Bookings",command=booking_details)
        btn_view_bookings.grid(row=2,column=0,ipady=20,ipadx=20,pady=5,padx=5)

        btn_recipt=ttk.Button(frame,text="Recipts",command=reciept)
        btn_recipt.grid(row=2,column=1,ipady=20,ipadx=20,padx=5,pady=5)

        btn_back=ttk.Button(frame,text="Log Out",command=lambda:[customer_menu.destroy(),customer_login.deiconify()],style="Red.TButton")
        btn_back.grid(row=3,column=0,ipady=20,ipadx=20,columnspan=2)
    
def staff_login():

    def staff_menu():

        login.withdraw()

        workerID=entry_ID.get()
    
        def customer_details():

            def search():

                def submit(entry_email):    

                    def search_edit():

                        def update():


                            if not entry_first_name.get():
                                messagebox.showerror("Error", "Please enter your firstname.")
                                return

                            # Presence check for surname
                            if not entry_surname.get():
                                messagebox.showerror("Error", "Please enter your surname.")
                                return

                            # format check for email
                            if "@" not in entry_email.get():
                                messagebox.showerror("Error", "Please enter a valid email address.")
                                return
                            

                            # Phone number format check
                            phone_number = entry_phone.get()
                            if len(phone_number) != 11 or not phone_number.startswith('07'):
                                messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                                return
                            
                            if not entry_password.get():
                                messagebox.showerror("Error", "Please enter a password.")
                                return

                        # Verification check for password
                            if entry_password.get() != entry_password2.get():
                                messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                                return

                            conn = sqlite3.connect("barbershop_bookings.db")
                            c = conn.cursor()


                            c.execute("""
                                UPDATE customers 
                                SET first_name = ?, 
                                    Surname = ?, 
                                    email = ?, 
                                    phone = ?, 
                                    password = ?
                                WHERE customerID = ?
                            """, (
                                entry_first_name.get(),
                                entry_surname.get(),
                                entry_email.get(),
                                entry_phone.get(),
                                entry_password.get(),
                                entry_ID.get()
                            ))

                            conn.commit()
                            conn.close()
                            messagebox.showinfo("Success", "Details updated successfully")


                            btn_update.config(text="edit",command =search_edit)

                            entry_first_name.config(state="disabled")
                            entry_surname.config(state="disabled")
                            entry_email.config(state="disabled")
                            entry_phone.config(state="disabled")
                            entry_password.config(state="disabled")

                            

                                
                        entry_first_name.config(state="normal") 
                        entry_surname.config(state="normal")
                        entry_email.config(state="normal") 
                        entry_phone.config(state="normal") 
                        entry_password.config(state="normal")  

                        btn_update.config(text="update",command=update)

                    
                    email=entry_email.get()

                    if not email:  # Check if input is empty
                        messagebox.showerror("Error", "Please enter a Worker ID")
                        return  # Exit the function if input is empty

                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()

                    c.execute("SELECT * FROM customers WHERE email=?", (email,))
                    details = c.fetchone()

                    if not details:  # Check if staff member is not found
                        messagebox.showerror("Error", "Staff member not found")
                        return

                    #search.withdraw()
                    
                    edit_window = tk.Toplevel()
                    edit_window.title("Edit Customer Details")
                    edit_window.config(bg="lightblue")

                    frame = tk.Frame(edit_window,bg="lightblue")
                    frame.grid(row=0, column=0, padx=20, pady=20)

                    lbl_details=Label(frame,text="Customer Details",bg="lightblue")
                    lbl_details.grid(row=0,column=1)

                    lbl_id=tk.Label(frame,text="customer ID",bg="lightblue")
                    lbl_id.grid(row=1,column=0)
                    workerID=tk.Entry(frame)
                    workerID.grid(row=1,column=1)
                    workerID.insert(0,details[0])
                    workerID.config(state="disabled")

                    lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
                    lbl_first_name.grid(row=2, column=0)
                    entry_first_name = tk.Entry(frame)
                    entry_first_name.grid(row=2, column=1)
                    entry_first_name.insert(0, details[1])
                    entry_first_name.config(state="disabled")  

                    lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
                    lbl_surname.grid(row=3, column=0)
                    entry_surname = tk.Entry(frame)
                    entry_surname.grid(row=3, column=1)
                    entry_surname.insert(0, details[2])
                    entry_surname.config(state="disabled")  

                    lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
                    lbl_email.grid(row=4, column=0)
                    entry_email = tk.Entry(frame)
                    entry_email.grid(row=4, column=1)
                    entry_email.insert(0, details[3])
                    entry_email.config(state="disabled")  

                    lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
                    lbl_phone.grid(row=5, column=0)
                    entry_phone = tk.Entry(frame)
                    entry_phone.grid(row=5, column=1)
                    entry_phone.insert(0, details[4])
                    entry_phone.config(state="disabled")  

                    lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
                    lbl_password.grid(row=6, column=0)
                    entry_password = tk.Entry(frame)
                    entry_password.grid(row=6, column=1)
                    entry_password.insert(0, details[5])
                    entry_password.config(state="disabled")  

                    lbl_password2=Label(frame,text="Re-enter password",bg="lightblue")
                    lbl_password2.grid(row=7,column=0)
                    entry_password2=Entry(frame)
                    entry_password2.grid(row=7,column=1)

    

                    btn_update = ttk.Button(frame, text="edit",command=search_edit)
                    btn_update.grid(row=8, column=1)

                    btn_back=ttk.Button(frame,text="back",command=lambda:[edit_window.destroy()],style="Red.TButton")
                    btn_back.grid(row=9,column=1)

                    conn.commit()

                    conn.close()

    

            
                search_customer=tk.Toplevel()
                search_customer.title("search customer")
                search_customer.config(bg="lightblue")

                frame=Frame(search_customer,bg="lightblue")
                frame.grid(row=0,column=0,pady=20,padx=20)

                lbl_Search=Label(frame,text="Search Customer",bg="lightblue",font=13)
                lbl_Search.grid(row=0,column=1)

                lbl_email=Label(frame,text="Email:",bg="lightblue")
                lbl_email.grid(row=1,column=0)
                entry_email=Entry(frame)
                entry_email.grid(row=1,column=1)

                btn_submit = ttk.Button(frame, text="Submit", command=lambda: submit(entry_email))
                btn_submit.grid(row=2,column=1)

                btn_back=ttk.Button(frame,text="Cancel",style='Red.TButton',command=lambda:[search_customer.destroy()])
                btn_back.grid(row=3,column=1)




            def AddCustomer():
                
                ############## ADD CUSTOMER #####################################

                def submit():

                    # Presence check for firstname
                    if not entry_firstname.get(): # checks to ensure there has been date input to entry_firstname
                        messagebox.showerror("Error", "Please enter your firstname.") # if data isnt entered, this displays message
                        return #returns user from submit subroutin

                    # Presence check for surname
                    if not entry_surname.get():
                        messagebox.showerror("Error", "Please enter your surname.")
                        return

                    # format check for email
                    if "@" not in entry_email.get(): #checks to ensure entry_email contains a @
                        messagebox.showerror("Error", "Please enter a valid email address.")
                        return

                    # Unique email check
                    conn = sqlite3.connect("barbershop_bookings.db") #connects to database
                    c = conn.cursor() #creates cursor
                    c.execute("SELECT COUNT(*) FROM customers WHERE email=?", (entry_email.get(),))
                    if c.fetchone()[0] > 0:
                        messagebox.showerror("Error", "Email already exists. Please use a different email.")
                        
                        return
                    

                    # Phone number format check
                    phone_number = entry_phone.get() #stores entry in variable
                    if len(phone_number) != 11 or not phone_number.startswith('07'): # ensures phone number is 11 numbers long and begins with 07
                        messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                        return

                # Verification check for password
                    if entry_password.get() != entry_password2.get(): #ensures that both password entrys match
                        messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                        return
                    


                    #ID Generation            
                    while True: 

                        number_combo=("") # creataes empty variable

                        for i in range(1,5):# begins for loop to add numbers to number combo

                            number=str(random.randrange(0,9))# produces random number
                            number_combo=str(number_combo+number)#adds number to number combo

                        customerID=("C"+(number_combo)) # adds "C" to begin of ID

                        c.execute("SELECT COUNT(*) FROM customers WHERE customerID=?", (customerID,)) # checks to ensure ID doesnt already exist
                        if c.fetchone()[0] == 0:
                            break 
                
                    messagebox.showinfo("Submitted", f"Data Submitted:\nFirstname: {entry_firstname.get()}\nSurname: {entry_surname.get()}\nEmail: {entry_email.get()}\nPhone: {entry_phone.get()}\nPassword: {entry_password.get()} \n Your CustomerID is:{customerID}") #confirms what data has been submitted by user



                    c.execute("INSERT INTO customers VALUES (:customerID,:entry_firstname, :entry_surname, :entry_email, :entry_phone, :entry_password)", #inserts all data into customers
                        { 
                                "customerID":customerID, 
                                "entry_firstname":entry_firstname.get(), 
                                "entry_surname":entry_surname.get(),
                                "entry_email":entry_email.get(),
                                "entry_phone":entry_phone.get(),
                                "entry_password":entry_password.get()

                                })

                    conn.commit() #commits chages

                    conn.close() #closes connection to database


                    #removes input from all entrys
                    entry_firstname.delete(0, tk.END)
                    entry_surname.delete(0, tk.END)
                    entry_email.delete(0, tk.END)
                    entry_phone.delete(0, tk.END)
                    entry_password.delete(0,tk.END)
                    entry_password2.delete(0,tk.END)

                    customer_details()

                    customer_details_window.destroy()


                add_customer = tk.Toplevel() # creates window add_customer
                add_customer.title("Adding customer")# titles window
                add_customer.config(bg="lightblue") #makes window lightblue

                frame = tk.Frame(add_customer,bg="lightblue") # creates frame
                frame.grid(row=0,column=0,padx=20, pady=20) #place frame

                lbl_title=tk.Label(frame,text="Add Customer",bg="lightblue") # creates label "add customer"
                lbl_title.grid(row=0,column=1) # places label

                lbl_firstname=tk.Label(frame,text="firstname:",bg="lightblue") #creates label  "first name"
                entry_firstname=tk.Entry(frame)
                lbl_firstname.grid(row=1,column=0)
                entry_firstname.grid(row=1,column=1) #creates entry for firstname

                lbl_surname=tk.Label(frame,text="surname:",bg="lightblue") # creates label for surname
                entry_surname=tk.Entry(frame)
                lbl_surname.grid(row=2,column=0)
                entry_surname.grid(row=2,column=1,)#creataes entry for surname


                lbl_email=tk.Label(frame,text="Email:",bg="lightblue")#creates label for email
                entry_email=tk.Entry(frame)
                lbl_email.grid(row=3,column=0)
                entry_email.grid(row=3,column=1)#creates entry for email


                lbl_phone=tk.Label(frame,text="Phone Number:",bg="lightblue")#creates label for phone number
                entry_phone=tk.Entry(frame)
                lbl_phone.grid(row=4,column=0)
                entry_phone.grid(row=4,column=1) #creates entry for phone number

                lbl_password=tk.Label(frame,text="Password:",bg="lightblue")#create label for password
                entry_password=tk.Entry(frame)
                lbl_password.grid(row=5,column=0)
                entry_password.grid(row=5,column=1) #creates entry for password

                lbl_password2=tk.Label(frame,text="Re-enter Password:",bg="lightblue")#creates label for re entering password
                lbl_password2.grid(row=6,column=0)
                entry_password2=Entry(frame)
                entry_password2.grid(row=6,column=1)#created entry for double entry password

                btn_submit = ttk.Button(frame, text="Submit", command=submit) # creates button that once clicked, call submit subroutine
                btn_submit.grid(row=7,column=1)

                btn_back=ttk.Button(frame,text="Cancel",command=add_customer.destroy,style='Red.TButton') #creates button that takes user back to custoemr login
                btn_back.grid(row=8,column=1)


            def edit_record(index):

                def update():
                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()

                    c.execute("""
                                UPDATE customers 
                                SET first_name = :first_name, 
                                    Surname = :surname, 
                                    email = :email, 
                                    phone = :phone, 
                                    password = :password 
                                WHERE customerID = :customerID
                            """, {
                                'first_name': entry_first_name.get(),
                                'surname': entry_surname.get(),
                                'email': entry_email.get(),
                                'phone': entry_phone.get(),
                                'password': entry_password.get(),
                                'customerID': customerID.get()
                                
                            })

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Details updated successfully")



                customerID = records[index][0]

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("SELECT * FROM customers WHERE customerID=?", (customerID,))
                customer_details = c.fetchone()

                edit_window = tk.Toplevel()
                edit_window.title("Edit Customer Details")
                edit_window.config(bg="lightblue")

                frame = tk.Frame(edit_window,bg="lightblue")
                frame.grid(row=0, column=0, padx=20, pady=20)

                lbl_details = Label(frame, text="Customer Details",bg="lightblue")
                lbl_details.grid(row=0, column=1)

                lbl_id = tk.Label(frame, text="Customer ID",bg="lightblue")
                lbl_id.grid(row=1, column=0)
                customerID = tk.Entry(frame)
                customerID.grid(row=1, column=1)
                customerID.insert(0, customer_details[0])
                customerID.config(state="disabled")

                lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
                lbl_first_name.grid(row=2, column=0)
                entry_first_name = tk.Entry(frame)
                entry_first_name.grid(row=2, column=1)
                entry_first_name.insert(0, customer_details[1])

                lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
                lbl_surname.grid(row=3, column=0)
                entry_surname = tk.Entry(frame)
                entry_surname.grid(row=3, column=1)
                entry_surname.insert(0, customer_details[2])

                lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
                lbl_email.grid(row=4, column=0)
                entry_email = tk.Entry(frame)
                entry_email.grid(row=4, column=1)
                entry_email.insert(0, customer_details[3])

                lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
                lbl_phone.grid(row=5, column=0)
                entry_phone = tk.Entry(frame)
                entry_phone.grid(row=5, column=1)
                entry_phone.insert(0, customer_details[4])

                lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
                lbl_password.grid(row=6, column=0)
                entry_password = tk.Entry(frame)
                entry_password.grid(row=6, column=1)
                entry_password.insert(0, customer_details[5])

                btn_submit = ttk.Button(frame, text="Submit", command=update)
                btn_submit.grid(row=7, column=1)

                btn_cancel = ttk.Button(frame, text="Cancel", style='Red.TButton', command=edit_window.destroy)
                btn_cancel.grid(row=8, column=1)


            def delete_record(index):

                confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to remove this customer?")
                if confirmation:


                    customerID = records[index][0]

                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()

                    c.execute("DELETE FROM customers WHERE customerID=?", (customerID,))

                    conn.commit()
                    conn.close()

                    customer_details()

                    customer_details_window.destroy()

            staff_menu.withdraw()

            customer_details_window = tk.Toplevel()
            customer_details_window.title("Customer Details")
            customer_details_window.config(bg="lightblue")

            frame = tk.Frame(customer_details_window, bg="lightblue")
            frame.grid(row=0, column=0, padx=10, pady=10)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT * FROM customers")
            records = c.fetchall()
            conn.close()

            amount = len(records)

            entry_widgets = []
            edit_buttons = []

            def create_entry_widgets(records, frame, entry_widgets, edit_buttons):
                
                for i, record in enumerate(records):
                    entry_widgets_row = []
                    for j, value in enumerate(record):
                        entry = ttk.Entry(frame)
                        entry.insert(0, value)
                        entry.grid(row=(i+2), column=(j+1), pady=3)
                        entry.config(state="disabled")
                        entry_widgets_row.append(entry)

                    edit_button = ttk.Button(frame, text="Edit", command=lambda idx=i: edit_record(idx))
                    edit_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                    edit_buttons.append(edit_button)

                    delete_button = ttk.Button(frame, text="Delete", style='Red.TButton', command=lambda idx=i: delete_record(idx))
                    delete_button.grid(row=(i+2), column=(len(record)+2), pady=3)

                    entry_widgets.append(entry_widgets_row)

                for i in range(1, amount + 1):
                    label = tk.Label(frame, text=str(i), bg="lightblue")
                    label.grid(row=i+1, column=0, pady=3)

            create_entry_widgets(records, frame, entry_widgets, edit_buttons)

    
            lbl_columns = ["Customer ID", "First Name", "Last Name", "Email", "Phone","Password"]
            for i, column in enumerate(lbl_columns, start=1):
                lbl_column = tk.Label(frame, text=column, bg="lightblue")
                lbl_column.grid(row=1, column=i)

            btn_add=ttk.Button(frame,text="add",command =AddCustomer)
            btn_add.grid(row=(amount+3),column=4)

            btn_search=ttk.Button(frame,text="search",command=search)
            btn_search.grid(row=(amount+3),column=5)

            btn_back = ttk.Button(frame, text="Back", command=lambda: [customer_details_window.destroy(), staff_menu.deiconify()], style="Red.TButton")
            btn_back.grid(row=(amount+4), column=4, pady=3,columnspan=2)

        def holiday(workerID):

            def request():

                def submit(workerID):

                    
                    today = datetime.date.today()
                    date = datetime.datetime.strptime(cal.get_date(), "%m/%d/%y").date()

                    if date < today:
                        messagebox.showerror("Error", "Selected date cannot be before today's date.")
                        return
                    
                    if len(entry_reason.get()) > 100:
                        messagebox.showerror("Error", "Reason should not exceed 100 characters.")
                        return

                    number_combo=("")

                    for i in range(1,5):

                        number=str(random.randrange(0,9))
                        number_combo=str(number_combo+number)

                    holidayID=("H"+(number_combo))

                    approved = False

                    

                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()



                    c.execute("INSERT INTO holidays VALUES (:holidayID, :workerID, :reason, :approved, :date)",
                    { 

                    "holidayID":holidayID,
                    "workerID":workerID,
                    "reason":entry_reason.get(),
                    "approved":approved,
                    "date":date
                    
                        })
                
                    conn.commit()
                    conn.close()

                    messagebox.showinfo("Success", "Holiday request has been made.")

                    
                    

                request=tk.Toplevel()
                request.title("Requesting time Off")
                request.config(bg="lightblue")

                frame=Frame(request,bg="lightblue")
                frame.grid(row=0,column=0,pady=20,padx=20)

                
                cal = Calendar(frame, selectmode="day", year=2024, month=3, day=1)
                cal.grid(row=0, column=1)


                lbl_reason=Label(frame,text="reason",bg="lightblue")
                lbl_reason.grid(row=1,column=0,sticky="E")
                entry_reason=Entry(frame)
                entry_reason.grid(row=1,column=1,stick="E")

                btn_submit=ttk.Button(frame,text="submit",command=lambda:[submit(workerID)])
                btn_submit.grid(row=5,column=1)

                btn_back=ttk.Button(frame,text="back",command=lambda:[request.destroy(),holiday.deiconify()],style='Red.TButton')
                btn_back.grid(row=6,column=1)
                

                holiday.withdraw()

            staff_menu.withdraw()

            holiday=tk.Toplevel()
            holiday.title("Holiday")
            holiday.config(bg="lightblue")

            frame = tk.Frame(holiday,bg="lightblue")
            frame.grid(row=0,column=0,padx=20, pady=20)

            # If there are holidays, display them in entry boxes
            def display(workerID):
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("SELECT * FROM holidays WHERE workerID=?", (workerID,))  
                holidays = c.fetchall()
                conn.commit()
                conn.close()

               

                if holidays:
                    for i, holiday_data in enumerate(holidays):
                        holiday_frame = Frame(holiday, bg="lightblue")
                        holiday_frame.grid(row=i+1, column=0, padx=20, pady=5)

                        # Display holiday details in entry boxes
                        holidayID, workerID, reason, approved, date = holiday_data

                        lbl_holidayID = Label(holiday_frame, text="Holiday ID:", bg="lightblue")
                        lbl_holidayID.grid(row=0, column=0, sticky="E")
                        entry_holidayID = Entry(holiday_frame)
                        entry_holidayID.insert(END, holidayID)
                        entry_holidayID.grid(row=0, column=1)

                        lbl_reason = Label(holiday_frame, text="Reason:", bg="lightblue")
                        lbl_reason.grid(row=1, column=0, sticky="E")
                        entry_reason = Entry(holiday_frame)
                        entry_reason.insert(END, reason)
                        entry_reason.grid(row=1, column=1)

                        lbl_approved = Label(holiday_frame, text="Approved:", bg="lightblue")
                        lbl_approved.grid(row=2, column=0, sticky="E")
                        entry_approved = Entry(holiday_frame)
                        entry_approved.insert(END, "Yes" if approved else "No")
                        entry_approved.grid(row=2, column=1)

                        lbl_date = Label(holiday_frame, text="Date:", bg="lightblue")
                        lbl_date.grid(row=3, column=0, sticky="E")
                        entry_date = Entry(holiday_frame)
                        entry_date.insert(END, date)
                        entry_date.grid(row=3, column=1)

                else:
                    # If there are no holidays, display a suitable message
                    no_holiday_lbl = Label(holiday, text="No holidays available.", bg="lightblue")
                    no_holiday_lbl.grid(row=1, column=0, padx=20, pady=5)

                btn_request=ttk.Button(holiday, text="Request Holiday", command=request)
                btn_request.grid(row=len(holidays)+2, column=0, pady=10)

                btn_back=ttk.Button(holiday, text="Back", command=lambda:[holiday.destroy(), staff_menu.deiconify()], style='Red.TButton')
                btn_back.grid(row=len(holidays)+3, column=0, pady=10)



            display(workerID)

        def details(workerID):


            staff_menu.withdraw()


            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            c.execute("SELECT * FROM staff WHERE workerID=?", (workerID,))
            staff_details = c.fetchone()

                    
               
                    
            account_window = tk.Toplevel()
            account_window.title("view account details")
            account_window.config(bg="lightblue")

            frame = tk.Frame(account_window,bg="lightblue")
            frame.grid(row=0, column=0, padx=20, pady=20)

            lbl_details=Label(frame,text="staff Details",bg="lightblue")
            lbl_details.grid(row=0,column=1)

            lbl_id=tk.Label(frame,text="Worker ID",bg="lightblue")
            lbl_id.grid(row=1,column=0)
            workerID=tk.Entry(frame)
            workerID.grid(row=1,column=1)
            workerID.insert(0,staff_details[0])
            workerID.config(state="disabled")

            lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
            lbl_first_name.grid(row=2, column=0)
            entry_first_name = tk.Entry(frame)
            entry_first_name.grid(row=2, column=1)
            entry_first_name.insert(0, staff_details[1])
            entry_first_name.config(state="disabled")  

            lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
            lbl_surname.grid(row=3, column=0)
            entry_surname = tk.Entry(frame)
            entry_surname.grid(row=3, column=1)
            entry_surname.insert(0, staff_details[2])
            entry_surname.config(state="disabled")  

            lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
            lbl_email.grid(row=4, column=0)
            entry_email = tk.Entry(frame)
            entry_email.grid(row=4, column=1)
            entry_email.insert(0, staff_details[3])
            entry_email.config(state="disabled")  

            lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
            lbl_phone.grid(row=5, column=0)
            entry_phone = tk.Entry(frame)
            entry_phone.grid(row=5, column=1)
            entry_phone.insert(0, staff_details[4])
            entry_phone.config(state="disabled")  

            lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
            lbl_password.grid(row=6, column=0)
            entry_password = tk.Entry(frame)
            entry_password.grid(row=6, column=1)
            entry_password.insert(0, staff_details[5])
            entry_password.config(state="disabled")  


            lbl_type=tk.Label(frame,text="TypeID",bg="lightblue")
            lbl_type.grid(row=7,column=0)
            entry_type=tk.Entry(frame)
            entry_type.grid(row=7,column=1)
            entry_type.insert(0,staff_details[6])
            entry_type.config(state="disabled")

            btn_back=ttk.Button(frame,text="back",command=lambda:[account_window.destroy(),staff_menu.deiconify()], style='Red.TButton')
            btn_back.grid(row=9,column=1)

            conn.commit()

            conn.close()
                
        def bookings():

            staff_menu.withdraw()

            view_bookings=tk.Toplevel()
            view_bookings.title("View Bookings")
            view_bookings.config(bg="lightblue")

            frame=Frame(view_bookings,bg="lightblue")
            frame.grid(row=0,column=0,pady=20,padx=20)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            c.execute("""
                SELECT bookingID, customerID, workerID, serviceID, date, time
                FROM bookings
            """)
            records = c.fetchall()
            conn.close()

            amount = len(records)
            
            entry_widgets = []
            approve_buttons = []
            decline_buttons = []

            def create_entry_widgets(records, frame, entry_widgets, approve_buttons, decline_buttons):

                if not records:
                    
                    lbl_no_requests = tk.Label(frame, text="No  bookings available", bg="lightblue")
                    lbl_no_requests.grid(row=2, column=1, columnspan=5, pady=3)
                    return
                
                
                lbl_BookingID = tk.Label(frame, text="BookingID", bg="lightblue")
                lbl_BookingID.grid(row=0, column=1)

                lbl_customerID=tk.Label(frame,text="Customer ID",bg="lightblue")
                lbl_customerID.grid(row=0,column=2)
                
                lbl_workerID = tk.Label(frame, text="WorkerID", bg="lightblue")
                lbl_workerID.grid(row=0, column=3)

                lbl_serviceID=tk.Label(frame,text="ServiceID",bg="lightblue")
                lbl_serviceID.grid(row=0,column=4)
               
                lbl_date = tk.Label(frame, text="Date", bg="lightblue")
                lbl_date.grid(row=0, column=5)

                lbl_time=tk.Label(frame,text="Time",bg="lightblue")
                lbl_time.grid(row=0,column=6)



                max_widths = [10] * len(records[0])  
        
        
                for record in records:
                    for j, value in enumerate(record):
                        max_widths[j] = max(max_widths[j], len(str(value)))




                for i, record in enumerate(records):
                    entry_widgets_row = []
                    for j, value in enumerate(record):
                        entry = ttk.Entry(frame)
                        entry.insert(0, value)
                        entry.grid(row=(i+2), column=(j+1), pady=3)
                        entry.config(state="disabled")
                        entry_widgets_row.append(entry)

                        entry.config(width=max(20, max_widths[j] + 2))

                    approve_button = ttk.Button(frame, text="Approve", command=lambda idx=i: approve_record(idx))
                    approve_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                    approve_buttons.append(approve_button)

                    decline_button = ttk.Button(frame, text="Cancel", style='Red.TButton',command=lambda idx=i:decline_record(idx))
                    decline_button.grid(row=(i+2), column=(len(record)+2), pady=3)
                    decline_buttons.append(decline_button)

                    entry_widgets.append(entry_widgets_row)

                for i in range(1, amount + 1):
                    label = tk.Label(frame, text=str(i),bg="lightblue")
                    label.grid(row=i+1, column=0, pady=3)

            def approve_record(index):

                confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to approve this booking?")
                if confirmation:
                    # Code for approving a record
                    booking_id = records[index][0]
                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()
                    
                    # Update the paid status in the payments table to True for the corresponding bookingID
                    c.execute("UPDATE payments SET paid = 1 WHERE bookingID = ?", (booking_id,))
                    
                    conn.commit()
                    conn.close()
                    
                    messagebox.showinfo("Approval", "Booking has been approved and payment status updated.")
                    # Refresh the booking display
                    view_bookings.destroy()
                    bookings()

            def decline_record(index):

                confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to Delete this booking?")
                if confirmation:
                    booking_id = records[index][0]
                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()
                    
                    # First, delete the booking from the bookings table
                    c.execute("DELETE FROM bookings WHERE bookingID = ?", (booking_id,))
                    
                    # Then, delete the corresponding payment from the payments table (if exists)
                    c.execute("DELETE FROM payments WHERE bookingID = ?", (booking_id,))
                    
                    conn.commit()
                    conn.close()
                    
                    messagebox.showinfo("Decline", "Booking has been deleted.")
                    # Refresh the booking display
                    view_bookings.destroy()
                    bookings()
                        

            create_entry_widgets(records, frame, entry_widgets, approve_buttons, decline_buttons)

            
            btn_back = ttk.Button(frame, text="Back", command=lambda:[view_bookings.destroy(), staff_menu.deiconify()], style="Red.TButton")
            btn_back.grid(row=(amount+4), column=4, pady=3)
    
        def rota(workerID):

            staff_menu.withdraw()

            shifts=tk.Toplevel()
            shifts.title("Shifts")
            shifts.config(bg="lightblue")

            frame=Frame(shifts,bg="lightblue")
            frame.grid(row=0,column=0,pady=20,padx=20)

            lbl_shifts=Label(frame,text="shifts",font=13,bg="lightblue")
            lbl_shifts.grid(row=0,column=3)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT * FROM rota WHERE workerID=?",(workerID,))
            records = c.fetchall()
            conn.close()

            if records:

                amount = len(records)
            
                entry_widgets = []

                for i, record in enumerate(records):
                    entry_widgets_row = []
                    for j, value in enumerate(record):
                        entry = ttk.Entry(frame)
                        entry.insert(0, value)
                        entry.grid(row=(i+2), column=(j+1), pady=3)
                        entry.config(state="disabled")
                        entry_widgets_row.append(entry)

                    entry_widgets.append(entry_widgets_row)

                for i in range(1, amount + 1):
                    label = tk.Label(frame, text=str(i),bg="lightblue")
                    label.grid(row=i+1, column=0, pady=3)

            else:
                amount = 0
                lbl_no_shifts = tk.Label(frame, text="No shifts scheduled.", bg="lightblue")
                lbl_no_shifts.grid(row=2, column=1, pady=3)

            btn_back=ttk.Button(frame,text="back",style="Red.TButton",command = lambda:[shifts.destroy(),staff_menu.deiconify()])
            btn_back.grid(row=(amount+2),column=3)

        staff_menu = tk.Toplevel()
        staff_menu.title("adding staff")
        staff_menu.config(bg="lightblue")

        frame = tk.Frame(staff_menu,bg="lightblue")
        frame.grid(row=0,column=0,padx=20, pady=20)

        lbl_addstaff=tk.Label(frame,text="Staff Menu",font=13,bg="light blue")
        lbl_addstaff.grid(row=0,column=1)

        btn_view_booking=ttk.Button(frame,text="View Bookings",command=bookings)
        btn_view_booking.grid(row=1,column=1,pady=5,ipady=20,padx=5,ipadx=20)

        btn_rota=ttk.Button(frame,text="View Rota",command = lambda:[rota(workerID)])
        btn_rota.grid(row=2,column=0,pady=5,ipady=20,padx=5,ipadx=20,columnspan=2)

        btn_details=ttk.Button(frame,text="Account Details",command=lambda:[details(workerID)])
        btn_details.grid(row=1,column=0,pady=5,padx=5,ipady=20,ipadx=20)

        btn_holiday=ttk.Button(frame,text="holiday",command=lambda:[holiday(workerID)])
        btn_holiday.grid(row=2,column=1,padx=5,pady=5,ipadx=20,ipady=20,columnspan=2)

        btn_customerdetails=ttk.Button(frame,text="customer details",command= customer_details)
        btn_customerdetails.grid(row=1,column=2,ipady=20,ipadx=20)

        btn_back=ttk.Button(frame,text="Back",command=lambda:[staff_menu.destroy(),main_menu.deiconify()],style="Red.TButton")
        btn_back.grid(row=3,column=1,ipady=20,ipadx=20,pady=5,padx=5)



    def submit():
        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT workerID, password, typeID FROM staff")
        rows = c.fetchall()
        conn.close()

        # Convert fetched data to list of tuples
        worker_details = [tuple(row) for row in rows]

        # Bubble sort function for sorting workerIDs
        def bubble_sort(arr):
            n = len(arr)
            for i in range(n):
                for j in range(0, n-i-1):
                    if arr[j][0] > arr[j+1][0]:
                        arr[j], arr[j+1] = arr[j+1], arr[j]

        # Sorting workerIDs using bubble sort
        bubble_sort(worker_details)

        # Binary search function for searching workerID
        def binary_search(arr, low, high, x):
            if high >= low:
                mid = (high + low) // 2
                if arr[mid][0] == x:
                    return mid
                elif arr[mid][0] > x:
                    return binary_search(arr, low, mid - 1, x)
                else:
                    return binary_search(arr, mid + 1, high, x)
            else:
                return -1

        # Searching for workerID
        worker_index = binary_search(worker_details, 0, len(worker_details) - 1, entry_ID.get())

        if worker_index != -1:
            workerID, password, typeID = worker_details[worker_index]
            if password == entry_password.get():
                if typeID == "T001":
                    messagebox.showinfo("Login Successful", "Welcome to the admin menu!")
                    login.withdraw()
                    admin_menu()
                else:
                    messagebox.showinfo("Login Successful", "Welcome to the staff menu!")
                    staff_menu()
                return

        messagebox.showerror("Login Failed", "Invalid workerID or password.")






    main_menu.withdraw()

    login=tk.Toplevel()
    login.title("Staff / Admin Login")
    login.config(bg="lightblue")

    frame=Frame(login,bg="lightblue")
    frame.grid(row=0,column=0,padx=20,pady=20)

    lbl_login=Label(frame,text="Staff / Admin Login",bg="lightblue",font=16)
    lbl_login.grid(row=0,column=1)

    lbl_ID=Label(frame,text="Worker ID:",bg="lightblue")
    lbl_ID.grid(row=1,column=0)
    entry_ID=Entry(frame)
    entry_ID.grid(row=1,column=1)

    lbl_password=Label(frame,bg="Lightblue",text="Password:")
    lbl_password.grid(row=2,column=0,pady=5)
    entry_password=Entry(frame)
    entry_password.grid(row=2,column=1)

    btn_submit=ttk.Button(frame,text="Submit",command=submit)
    btn_submit.grid(row=3,column=1)

    btn_back=ttk.Button(frame,text="Back",style='Red.TButton',command=lambda:[login.destroy(),main_menu.deiconify()])
    btn_back.grid(row=4,column=1)

def admin_menu():

    def holiday():


        admin_menu.withdraw()

        holiday_window = tk.Toplevel()
        holiday_window.title("Holiday")
        holiday_window.config(bg="lightblue")

        frame = tk.Frame(holiday_window, bg="lightblue")
        frame.grid(row=0, column=0, padx=10, pady=10)

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT * FROM holidays WHERE approved = 0")  # Filter holidays where approval is FALSE
        records = c.fetchall()
        conn.close()

        amount = len(records)
        
        entry_widgets = []
        approve_buttons = []
        decline_buttons = []

        def create_entry_widgets(records, frame, entry_widgets, approve_buttons, decline_buttons):

            if not records:
                
                lbl_no_requests = tk.Label(frame, text="No pending holiday requests", bg="lightblue")
                lbl_no_requests.grid(row=2, column=1, columnspan=5, pady=3)
                return
            
            
            lbl_holidayID = tk.Label(frame, text="HolidayID", bg="lightblue")
            lbl_holidayID.grid(row=1, column=1)
            
            lbl_workerID = tk.Label(frame, text="WorkerID", bg="lightblue")
            lbl_workerID.grid(row=1, column=2)
            
            lbl_reason = tk.Label(frame, text="Reason", bg="lightblue")
            lbl_reason.grid(row=1, column=3)
            
            lbl_date = tk.Label(frame, text="Date", bg="lightblue")
            lbl_date.grid(row=1, column=4)

            

            max_widths = [10] * len(records[0])  
    
    
            for record in records:
                for j, value in enumerate(record):
                    max_widths[j] = max(max_widths[j], len(str(value)))




            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                    entry.config(width=max(20, max_widths[j] + 2))

                approve_button = ttk.Button(frame, text="Approve", command=lambda idx=i: approve_record(idx))
                approve_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                approve_buttons.append(approve_button)

                decline_button = ttk.Button(frame, text="Decline", style='Red.TButton',command=lambda idx=i:decline_record(idx))
                decline_button.grid(row=(i+2), column=(len(record)+2), pady=3)
                decline_buttons.append(decline_button)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)

        def approve_record(index):

            confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to approve this holiday request?")
            if confirmation:
            # Code for approving a record
                holiday_id = records[index][0]
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("UPDATE holidays SET approved = 1 WHERE holidayID = ?", (holiday_id,))
                conn.commit()
                conn.close()
                messagebox.showinfo("Approval", "Holiday has been approved.")
                # Refresh the holiday display
                holiday_window.destroy()
                holiday()

        def decline_record(index):

            confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to Decline this holiday request?")
            if confirmation:

                holiday_id = records[index][0]
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("DELETE FROM holidays WHERE holidayID = ?", (holiday_id,))
                conn.commit()
                conn.close()
                messagebox.showinfo("Decline", "Holiday request has been declined and removed.")
                # Refresh the holiday display
                holiday_window.destroy()
                holiday()
            

        create_entry_widgets(records, frame, entry_widgets, approve_buttons, decline_buttons)

        
        btn_back = ttk.Button(frame, text="Back", command=lambda:[holiday_window.destroy(), admin_menu.deiconify()], style="Red.TButton")
        btn_back.grid(row=(amount+4), column=4, pady=3)
   
    def type():
        
        admin_menu.withdraw()

        def add_type():


            def submit():


                # Check if job role and description fields are not empty
                if not entry_role.get():
                    messagebox.showerror("Error", "Please enter the job role.")

                    entry_role.delete(0, tk.END)
                    entry_description.delete(0, tk.END)
                    return
                
                if len(entry_description.get()) > 100:
                    messagebox.showerror("Error", "Description should not exceed 100 characters.")
                    entry_role.delete(0, tk.END)
                    entry_description.delete(0, tk.END)
                    return




                conn=sqlite3.connect("barbershop_bookings.db")

                c=conn.cursor()

                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                typeID=("T"+(number_combo))

                c.execute("SELECT COUNT(*) FROM job_types WHERE typeID=?", (typeID,))


                
                c.execute("INSERT INTO job_types VALUES (:typeID, :entry_role, :job_description)",
                    { 
                        "typeID":typeID,
                        "entry_role":entry_role.get(),
                        "job_description":entry_description.get()

                        })

                conn.commit()

                conn.close()

               
                entry_role.delete(0, tk.END)
                entry_description.delete(0, tk.END)

                messagebox.showinfo("Success", "job type added.")

                type_window.destroy()

    
                type()
                

            

            add_type=tk.Toplevel()
            add_type.title("Add Job Type")
            add_type.config(bg="lightblue")

            frame=Frame(add_type,bg="lightblue")
            frame.grid(row=0,column=0,pady=20,padx=20)

            lbl_type=Label(frame,text="Add Type",bg="lightblue")
            lbl_type.grid(row=0,column=1)

            lbl_role=Label(frame,text="Job Role",bg="lightblue")
            entry_role=Entry(frame)
            lbl_role.grid(row=2,column=0)
            entry_role.grid(row=2,column=1)

            lbl_description=Label(frame,text="Role Description",bg="lightblue")
            entry_description=Entry(frame)
            lbl_description.grid(row=3,column=0)
            entry_description.grid(row=3,column=1)

            btn_submit=ttk.Button(frame,text="Submit",command=submit)
            btn_submit.grid(row=4,column=1)

            btn_back=ttk.Button(frame,text="Cancel",command=add_type.destroy,style='Red.TButton')
            btn_back.grid(row=5,column=1)


        type_window=tk.Toplevel()
        type_window.title("Job Types")
        type_window.config(bg="lightblue")

        frame=tk.Frame(type_window,bg="lightblue")
        frame.grid(row=0,column=0,padx=20,pady=20)

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT * FROM job_types")
        records = c.fetchall()
        conn.close()

        amount = len(records)


        entry_widgets = []
        edit_buttons = []

        def create_entry_widgets(records, frame, entry_widgets, edit_buttons):

            max_widths = [10] * len(records[0])  
    
    
            for record in records:
                for j, value in enumerate(record):
                    max_widths[j] = max(max_widths[j], len(str(value)))

            
            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                    entry.config(width=max(20, max_widths[j] + 2))  

                    edit_button = ttk.Button(frame, text="Edit", command=lambda idx=i: edit_record(idx))
                    edit_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                    edit_buttons.append(edit_button)

                    delete_button = ttk.Button(frame, text="Delete", style='Red.TButton',command=lambda idx=i:delete_record(idx))
                    delete_button.grid(row=(i+2), column=(len(record)+2), pady=3)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)


        def edit_record(index):

            def update():

                if not entry_role.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if len(entry_description.get()) > 100:
                    messagebox.showerror("Error", "Description should not exceed 100 characters.")
                    return

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("""
                            UPDATE job_types 
                            SET job_role = :job_role, 
                                job_description = :job_description
                            WHERE typeID = :typeID
                        """, {
                            'job_role': entry_role.get(),
                            'job_description': entry_description.get(),
                            'typeID': typeID.get()


                            
                        })

                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Details updated successfully")

                type_window.destroy()

    
                type()

                

                entry_role.delete(0, tk.END)
                entry_description.delete(0, tk.END)
                    
                
                
                    

            typeID = records[index][0]
            

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            c.execute("SELECT * FROM job_types WHERE typeID=?", (typeID,))
            type_details = c.fetchone()

                
                
            edit_window = tk.Toplevel()
            edit_window.title("Edit type Details")
            edit_window.config(bg="lightblue")

            frame = tk.Frame(edit_window,bg="lightblue")
            frame.grid(row=0, column=0, padx=20, pady=20)

            lbl_details=Label(frame,text="type Details",bg="lightblue")
            lbl_details.grid(row=0,column=1)

            lbl_id=tk.Label(frame,text="type ID",bg="lightblue")
            lbl_id.grid(row=1,column=0)
            typeID=tk.Entry(frame)
            typeID.grid(row=1,column=1)
            typeID.insert(0,type_details[0])
            typeID.config(state="disabled")
            

            lbl_role = tk.Label(frame, text="Job Role:",bg="lightblue")
            lbl_role.grid(row=2, column=0)
            entry_role = tk.Entry(frame)
            entry_role.grid(row=2, column=1)
            entry_role.insert(0, type_details[1])
              

            lbl_description = tk.Label(frame, text="Job Description:",bg="lightblue")
            lbl_description.grid(row=3, column=0)
            entry_description = tk.Entry(frame)
            entry_description.grid(row=3, column=1)
            entry_description.insert(0, type_details[2])
              

            btn_submit=ttk.Button(frame,text="submit",command=update)
            btn_submit.grid(row=8,column=1)

            btn_cancel=ttk.Button(frame,text="cancel",style='Red.TButton',command=edit_window.destroy)
            btn_cancel.grid(row=9,column=1)
           

        def delete_record(index):

            confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to Decline this holiday request?")
            if confirmation:
            
                typeID = records[index][0]

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("DELETE FROM job_types WHERE typeID=?", (typeID,))

                

                conn.commit()

                conn.close()

                messagebox.showinfo("Success", "job type has been deleted")

                type_window.destroy()

        
                type()


        create_entry_widgets(records, frame, entry_widgets, edit_buttons)

        lbl_typeID=Label(frame,text="TypeID",bg="lightblue")
        lbl_typeID.grid(row=0,column=1)

        lbl_role=Label(frame,text="Job Role",bg="lightblue")
        lbl_role.grid(row=0,column=2)

        lbl_description=Label(frame,text="description",bg="lightblue")
        lbl_description.grid(row=0,column=3)

        btn_add=ttk.Button(frame,text="add type",command=add_type)
        btn_add.grid(row=(amount+2),column=3)

        btn_back=ttk.Button(frame,text="Back",command=lambda:[type_window.destroy(),admin_menu.deiconify()],style='Red.TButton')
        btn_back.grid(row=(amount+3),column=3)

    def staff_details():

        def search():

            def submit():    

   
                
                def search_edit():

                    def update():


                        if not entry_first_name.get():
                            messagebox.showerror("Error", "Please enter your firstname.")
                            return

                        # Presence check for surname
                        if not entry_surname.get():
                            messagebox.showerror("Error", "Please enter your surname.")
                            return

                        # format check for email
                        if "@" not in entry_email.get():
                            messagebox.showerror("Error", "Please enter a valid email address.")
                            return

                        # Unique email check
                        conn = sqlite3.connect("barbershop_bookings.db")
                        c = conn.cursor()
                        c.execute("SELECT COUNT(*) FROM customers WHERE email=?", (entry_email.get(),))
                        if c.fetchone()[0] > 0:
                            messagebox.showerror("Error", "Email already exists. Please use a different email.")
                            
                            return
                        

                        # Phone number format check
                        phone_number = entry_phone.get()
                        if len(phone_number) != 11 or not phone_number.startswith('07'):
                            messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                            return
                        
                        if not entry_password.get():
                            messagebox.showerror("Error", "Please enter a password.")
                            return

                    # Verification check for password
                        if entry_password.get() != entry_password2.get():
                            messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                            return

                        conn = sqlite3.connect("barbershop_bookings.db")
                        c = conn.cursor()

                        c.execute("""
                            UPDATE staff 
                            SET firstname = :firstname, 
                                Surname = :surname, 
                                email = :email, 
                                phone_number = :phone_number, 
                                password = :password 
                            WHERE workerID = :workerID
                        """, {
                            'firstname': entry_first_name.get(),
                            'surname': entry_surname.get(),
                            'email': entry_email.get(),
                            'phone_number': entry_phone.get(),
                            'password': entry_password.get(),
                            'workerID': entry_ID.get()
                            
                        })

                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Success", "Details updated successfully")

                        btn_update.config(text="edit",command =search_edit)

                        entry_first_name.config(state="disabled")
                        entry_surname.config(state="disabled")
                        entry_email.config(state="disabled")
                        entry_phone.config(state="disabled")
                        entry_password.config(state="disabled")

                        

                               
                    entry_first_name.config(state="normal") 
                    entry_surname.config(state="normal")
                    entry_email.config(state="normal") 
                    entry_phone.config(state="normal") 
                    entry_password.config(state="normal")  

                    btn_update.config(text="update",command=update)

                
                workerID=entry_ID.get()

                if not workerID:  # Check if input is empty
                    messagebox.showerror("Error", "Please enter a Worker ID")
                    return  # Exit the function if input is empty

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("SELECT * FROM staff WHERE workerID=?", (workerID,))
                staff_details = c.fetchone()

                if not staff_details:  # Check if staff member is not found
                    messagebox.showerror("Error", "Staff member not found")
                    return

                search.withdraw()
                
                edit_window = tk.Toplevel()
                edit_window.title("Edit Customer Details")
                edit_window.config(bg="lightblue")

                frame = tk.Frame(edit_window,bg="lightblue")
                frame.grid(row=0, column=0, padx=20, pady=20)

                lbl_details=Label(frame,text="Customer Details",bg="lightblue")
                lbl_details.grid(row=0,column=1)

                lbl_id=tk.Label(frame,text="Worker ID",bg="lightblue")
                lbl_id.grid(row=1,column=0)
                workerID=tk.Entry(frame)
                workerID.grid(row=1,column=1)
                workerID.insert(0,staff_details[0])
                workerID.config(state="disabled")

                lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
                lbl_first_name.grid(row=2, column=0)
                entry_first_name = tk.Entry(frame)
                entry_first_name.grid(row=2, column=1)
                entry_first_name.insert(0, staff_details[1])
                entry_first_name.config(state="disabled")  

                lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
                lbl_surname.grid(row=3, column=0)
                entry_surname = tk.Entry(frame)
                entry_surname.grid(row=3, column=1)
                entry_surname.insert(0, staff_details[2])
                entry_surname.config(state="disabled")  

                lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
                lbl_email.grid(row=4, column=0)
                entry_email = tk.Entry(frame)
                entry_email.grid(row=4, column=1)
                entry_email.insert(0, staff_details[3])
                entry_email.config(state="disabled")  

                lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
                lbl_phone.grid(row=5, column=0)
                entry_phone = tk.Entry(frame)
                entry_phone.grid(row=5, column=1)
                entry_phone.insert(0, staff_details[4])
                entry_phone.config(state="disabled")  

                lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
                lbl_password.grid(row=6, column=0)
                entry_password = tk.Entry(frame)
                entry_password.grid(row=6, column=1)
                entry_password.insert(0, staff_details[5])
                entry_password.config(state="disabled")  

                lbl_password2=Label(frame,text="Re-enter password")
                lbl_password2.grid(row=7,column=0)
                entry_password2=Entry(frame)
                entry_password2.grid(row=7,column=1)

                lbl_type=tk.Label(frame,text="TypeID",bg="lightblue")
                lbl_type.grid(row=7,column=0)
                entry_type=tk.Entry(frame)
                entry_type.grid(row=8,column=1)
                entry_type.insert(0,staff_details[6])
                entry_type.config(state="disabled")

                btn_update = ttk.Button(frame, text="edit",command=search_edit)
                btn_update.grid(row=9, column=1)

                btn_back=ttk.Button(frame,text="back",command=lambda:[edit_window.destroy(),search.deiconify()],style="Red.TButton")
                btn_back.grid(row=10,column=1)

                conn.commit()

                conn.close()
            
            
            
            search=tk.Toplevel()
            search.title("seach menu")
            search.config(bg="lightblue")

            frame=tk.Frame(search,bg="lightblue")
            frame.grid(row=0,column=0,padx=20,pady=20)

            lbl_details=tk.Label(frame,text="search menu",bg="lightblue")
            lbl_details.grid(row=0,column=1)

        
            lbl_ID=tk.Label(frame,text="Worker ID",bg="lightblue")
            entry_ID=tk.Entry(frame)
            lbl_ID.grid(row=1,column=0)
            entry_ID.grid(row=1,column=1)

            btn_submit=ttk.Button(frame,text="submit",command=submit)
            btn_submit.grid(row=2,column=1)

            btn_back=ttk.Button(frame,text="Cancel",command=lambda:[search.destroy()])
            btn_back.grid(row=3,column=1)

        def add_staff():

            
            def submit():


                if not entry_firstname.get():
                    messagebox.showerror("Error", "Please enter your firstname.")
                    return

                # Presence check for surname
                if not entry_surname.get():
                    messagebox.showerror("Error", "Please enter your surname.")
                    return

                # format check for email
                if "@" not in entry_email.get():
                    messagebox.showerror("Error", "Please enter a valid email address.")
                    return

                # Unique email check
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("SELECT COUNT(*) FROM staff WHERE email=?", (entry_email.get(),))
                if c.fetchone()[0] > 0:
                    messagebox.showerror("Error", "Email already exists. Please use a different email.")
                    
                    return
                

                # Phone number format check
                phone_number = entry_phone.get()
                if len(phone_number) != 11 or not phone_number.startswith('07'):
                    messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                    return
                
                if not entry_password.get():
                    messagebox.showerror("Error", "Please enter a password.")
                    return

            # Verification check for password
                if entry_password.get() != entry_password2.get():
                    messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                    return
                
                if not entry_password.get():
                    messagebox.showerror("Error", "Please enter a password.")
                    return
                
                if not click_job.get():
                    messagebox.showerror("Error", "Please select a job.")
                    return




                messagebox.showinfo("Submitted", f"Data Submitted:\nFirstname: {entry_firstname.get()}\nSurname: {entry_surname.get()}\nEmail: {entry_email.get()}\nPhone: {entry_phone.get()}\nPassword: {entry_password.get()}")

                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                staffID=("S"+(number_combo))


                conn=sqlite3.connect("barbershop_bookings.db")

                c=conn.cursor()

                selected_job_role=click_job.get()

                c.execute("SELECT typeID FROM job_types WHERE job_role = ?",(selected_job_role,))


                type_record = c.fetchone()

                typeID = type_record[0] if type_record else None

                c.execute("INSERT INTO staff VALUES (:staffID,:entry_firstname, :entry_surname, :entry_email, :entry_phone, :entry_password,:typeID)",
                { 
                        "staffID":staffID,
                        "entry_firstname":entry_firstname.get(),
                        "entry_surname":entry_surname.get(),
                        "entry_email":entry_email.get(),
                        "entry_phone":entry_phone.get(),
                        "entry_password":entry_password.get(),
                        "typeID":typeID
                        
                        })
                conn.commit()

                conn.close()

                entry_firstname.delete(0, tk.END)
                entry_surname.delete(0, tk.END)
                entry_email.delete(0, tk.END)
                entry_phone.delete(0, tk.END)
                entry_password.delete(0,tk.END)

                staff_detailswindow.destroy()
                staff_details()
                
            
            add_staff=tk.Toplevel()
            add_staff.title("Add Staff")
            add_staff.config(bg="lightblue")

            frame=Frame(add_staff,bg="lightblue")
            frame.grid(row=0,column=0,padx=20,pady=20,)

            lbl_add_staff=tk.Label(frame,text="Add Staff",bg="lightblue")
            lbl_add_staff.grid(row=0,column=1)

            lbl_firstname=tk.Label(frame,text="First Name",bg="lightblue")
            entry_firstname=tk.Entry(frame)
            lbl_firstname.grid(row=1,column=0)
            entry_firstname.grid(row=1,column=1)


            lbl_surname=tk.Label(frame,text="Surname",bg="lightblue")
            entry_surname=tk.Entry(frame)
            lbl_surname.grid(row=2,column=0)
            entry_surname.grid(row=2,column=1)


            lbl_email=tk.Label(frame,text="Email",bg="lightblue")
            entry_email=tk.Entry(frame)
            lbl_email.grid(row=3,column=0)
            entry_email.grid(row=3,column=1)

        
            lbl_phone=tk.Label(frame,text="Phone Number",bg="lightblue")
            entry_phone=tk.Entry(frame)
            lbl_phone.grid(row=4,column=0)
            entry_phone.grid(row=4,column=1)


            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
            c.execute("SELECT job_role FROM job_types")
            roles = c.fetchall()
            conn.close()


            lbl_jobrole=Label(frame,text="Job role",bg="lightblue")
            lbl_jobrole.grid(row=5,column=0)
            job_roles = [role[0] for role in roles]
            click_job = tk.StringVar()
            drop_job = ttk.OptionMenu(frame, click_job, click_job.get(), *job_roles, style="White.TButton")
            drop_job.grid(row=5, column=1)

            lbl_password=tk.Label(frame,text="Password",bg="lightblue")
            entry_password=tk.Entry(frame)
            lbl_password.grid(row=6,column=0)
            entry_password.grid(row=6,column=1)

            lbl_password2=Label(frame,text="re-enter password:",bg="lightblue")
            lbl_password2.grid(row=7,column=0)
            entry_password2=Entry(frame)
            entry_password2.grid(row=7,column=1)

            btn_submit=ttk.Button(frame,text="Submit",command = submit)
            btn_submit.grid(row=8,column=1)

            btn_back=ttk.Button(frame,text="Cancel",command=lambda:[add_staff.destroy()],style='Red.TButton')
            btn_back.grid(row=9,column=1)

        admin_menu.withdraw()

        staff_detailswindow=tk.Toplevel()
        staff_detailswindow.title("Staff Details")
        staff_detailswindow.config(bg="lightblue")

        frame=tk.Frame(staff_detailswindow,bg="lightblue")
        frame.grid(row=0,column=0,padx=10,pady=10)

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT * FROM staff")
        records = c.fetchall()
        conn.close()

        amount = len(records)
        
        entry_widgets = []
        edit_buttons = []

        def create_entry_widgets(records, frame, entry_widgets, edit_buttons):
            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                    edit_button = ttk.Button(frame, text="Edit", command=lambda idx=i: edit_record(idx))
                    edit_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                    edit_buttons.append(edit_button)

                    delete_button = ttk.Button(frame, text="Delete", style='Red.TButton',command=lambda idx=i:delete_record(idx))
                    delete_button.grid(row=(i+2), column=(len(record)+2), pady=3)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)

        def edit_record(index):

            def update():

                if not entry_first_name.get():
                    messagebox.showerror("Error", "Please enter your firstname.")
                    return

                        # Presence check for surname
                if not entry_surname.get():
                    messagebox.showerror("Error", "Please enter your surname.")
                    return

                    # format check for email
                if "@" not in entry_email.get():
                    messagebox.showerror("Error", "Please enter a valid email address.")
                    return

                        # Unique email check
                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("SELECT COUNT(*) FROM customers WHERE email=?", (entry_email.get(),))
                if c.fetchone()[0] > 0:
                    messagebox.showerror("Error", "Email already exists. Please use a different email.")
                            
                    return
                        

                        # Phone number format check
                phone_number = entry_phone.get()
                if len(phone_number) != 11 or not phone_number.startswith('07'):
                    messagebox.showerror("Error", "Invalid phone number. It should be 11 digits long and start with '07'.")
                    return
                        
                if not entry_password.get():
                    messagebox.showerror("Error", "Please enter a password.")
                    return

                    # Verification check for password
                if entry_password.get() != entry_password2.get():
                    messagebox.showerror("Error", "Passwords do not match. Please re-enter.")
                    return

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("""
                            UPDATE staff 
                            SET firstname = :firstname, 
                                Surname = :surname, 
                                email = :email, 
                                phone_number = :phone_number, 
                                password = :password 
                            WHERE workerID = :workerID
                        """, {
                            'firstname': entry_first_name.get(),
                            'surname': entry_surname.get(),
                            'email': entry_email.get(),
                            'phone_number': entry_phone.get(),
                            'password': entry_password.get(),
                            'workerID': workerID.get()
                            
                        })

                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Details updated successfully")

            workerID = records[index][0]
            

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            c.execute("SELECT * FROM staff WHERE workerID=?", (workerID,))
            staff_details = c.fetchone()

                
                
            edit_window = tk.Toplevel()
            edit_window.title("Edit Customer Details")
            edit_window.config(bg="lightblue")

            frame = tk.Frame(edit_window,bg="lightblue")
            frame.grid(row=0, column=0, padx=20, pady=20)

            lbl_details=Label(frame,text="Customer Details",bg="lightblue")
            lbl_details.grid(row=0,column=1)

            lbl_id=tk.Label(frame,text="Worker ID",bg="lightblue")
            lbl_id.grid(row=1,column=0)
            workerID=tk.Entry(frame)
            workerID.grid(row=1,column=1)
            workerID.insert(0,staff_details[0])
            

            lbl_first_name = tk.Label(frame, text="First Name:",bg="lightblue")
            lbl_first_name.grid(row=2, column=0)
            entry_first_name = tk.Entry(frame)
            entry_first_name.grid(row=2, column=1)
            entry_first_name.insert(0, staff_details[1])
              

            lbl_surname = tk.Label(frame, text="Surname:",bg="lightblue")
            lbl_surname.grid(row=3, column=0)
            entry_surname = tk.Entry(frame)
            entry_surname.grid(row=3, column=1)
            entry_surname.insert(0, staff_details[2])
              

            lbl_email = tk.Label(frame, text="Email:",bg="lightblue")
            lbl_email.grid(row=4, column=0)
            entry_email = tk.Entry(frame)
            entry_email.grid(row=4, column=1)
            entry_email.insert(0, staff_details[3])
            

            lbl_phone = tk.Label(frame, text="Phone:",bg="lightblue")
            lbl_phone.grid(row=5, column=0)
            entry_phone = tk.Entry(frame)
            entry_phone.grid(row=5, column=1)
            entry_phone.insert(0, staff_details[4])
              

            lbl_password = tk.Label(frame, text="Password:",bg="lightblue")
            lbl_password.grid(row=6, column=0)
            entry_password = tk.Entry(frame)
            entry_password.grid(row=6, column=1)
            entry_password.insert(0, staff_details[5])

            lbl_password2=Label(frame,text="Re-enter Password",bg="lightblue")
            lbl_password2.grid(row=7,column=0)
            entry_password2=Entry(frame)
            entry_password2.grid(row=7,column=1)
              


            lbl_type=tk.Label(frame,text="TypeID",bg="lightblue")
            lbl_type.grid(row=8,column=0)
            entry_type=tk.Entry(frame)
            entry_type.grid(row=8,column=1)
            entry_type.insert(0,staff_details[6])

            btn_submit=ttk.Button(frame,text="submit",command=update)
            btn_submit.grid(row=9,column=1)

            btn_cancel=ttk.Button(frame,text="cancel",style='Red.TButton',command=edit_window.destroy())
            btn_cancel.grid(row=10,column=1)
           

        def delete_record(index):

            confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to remove this worker?")
            if confirmation:
            
                workerID = records[index][0]
                print(workerID)

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("DELETE FROM staff WHERE workerID=?", (workerID,))

                c.execute("DELETE FROM bookings WHERE workerID=?", (workerID,))

                conn.commit()

                conn.close()

                messagebox.showinfo("Successful", "worker has been removed.")

                staff_detailswindow.destroy()
                staff_details()


        create_entry_widgets(records, frame, entry_widgets, edit_buttons)

                

        lbl_workerID=tk.Label(frame,text="workerID",bg="lightblue") 
        lbl_workerID.grid(row=1,column=1)

        lbl_firstname=tk.Label(frame,text="Firname",bg="lightblue")
        lbl_firstname.grid(row=1,column=2)

        lbl_surname=tk.Label(frame,text="Suranme",bg="lightblue")
        lbl_surname.grid(row=1,column=3)

        lbl_email=tk.Label(frame,text="email",bg="lightblue")
        lbl_email.grid(row=1,column=4)

        lbl_phone=tk.Label(frame,text="Phone",bg="lightblue")
        lbl_phone.grid(row=1,column=5)

        lbl_password=tk.Label(frame,text="Password",bg="lightblue")
        lbl_password.grid(row=1,column=6)
        
        lbl_type=tk.Label(frame,text="TypeID",bg="lightblue")
        lbl_type.grid(row=1,column=7)
        
        btn_search=ttk.Button(frame,text="search",command= search)
        btn_search.grid(row=(amount+2),column=3,pady=3,columnspan=2)

        btn_add=ttk.Button(frame,text="Add staff",command=add_staff)
        btn_add.grid(row=amount+2,column=4,pady=3,columnspan=2)

        btn_back=ttk.Button(frame,text="back",command=lambda:[staff_detailswindow.destroy(),admin_menu.deiconify()],style="Red.TButton")
        btn_back.grid(row=(amount+4),column=4,pady=3)

    def rotaview():

        def add_shift():

            def submit():

                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                availabilityID=("A"+(number_combo))

                if click.get() == "worker":
                    messagebox.showerror("Error", "invalid input.")
                    return

                # Check if start time and end time are selected
                if not start_hour_var.get() or not start_minute_var.get() or not end_hour_var.get() or not end_minute_var.get():
                    messagebox.showerror("Error", "missing input.")
                    return
                
                selected_date = cal.get_date()
                selected_date = datetime.datetime.strptime(selected_date, "%m/%d/%y").date()


                if selected_date < today:
                    messagebox.showerror("Error", "Selected date cannot be before today's date.")
                    return

                start_time = f"{start_hour_var.get()}:{start_minute_var.get()}"
                end_time = f"{end_hour_var.get()}:{end_minute_var.get()}"

                selected_worker = click.get()

                # Split the selected_worker into first and last names if it contains a valid value
                if selected_worker:
                    selected_first_name, selected_last_name = selected_worker.split(' ')
                else:
                    messagebox.showerror("Error", "Invalid selected worker.")
                    return

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("SELECT workerID FROM staff WHERE firstname = ? AND surname = ?", (selected_first_name, selected_last_name))
                result = c.fetchone()
                worker_id = result[0]

                
                c.execute("SELECT * FROM rota WHERE workerID = ? AND date = ?", (worker_id, selected_date))
                existing_shift = c.fetchone()

                if existing_shift:
                    messagebox.showerror("Error", "Selected worker already has a shift on the selected date.")
                    conn.close()
                    return
                
                date=cal.get_date()

                selected_worker = click.get()

                if selected_worker:
                    selected_first_name, selected_last_name = selected_worker.split(' ')
                else:
                    messagebox.showerror("Error", "Invalid selected worker.")
                    return
                
                

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()
                c.execute("SELECT workerID FROM staff WHERE firstname = ? AND surname = ?", (selected_first_name, selected_last_name))
                result = c.fetchone()          

                ID = result[0]
                print("WorkerID:", ID)

                c.execute("INSERT INTO rota VALUES (:availabilityID,:workerID, :date,:startTime,:endTime)",
                    { 
                            "availabilityID":availabilityID,
                            "workerID":ID,
                            "date":date,
                            "startTime":start_time,
                            "endTime":end_time

                        })
                
                conn.commit()

                conn.close()

                messagebox.showinfo("Success", "Shift has been added successfully.")


        
            add_rota = Toplevel()
            add_rota.title("Create staff Rota")
            add_rota.config(bg="lightblue")

            frame = Frame(add_rota,bg="lightblue")
            frame.grid(row=0, column=0, padx=20, pady=20)

            today = datetime.date.today()

            cal = Calendar(frame,selectmode="day", year=today.year, month=today.month, day=today.day)
            cal.grid(row=0, column=0,columnspan=2)

            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()
    
            c.execute("SELECT firstname, surname FROM staff")
            worker_names = [f"{record[0]} {record[1]}" for record in c.fetchall()]
    
            conn.commit()
            conn.close()
    
            click = StringVar()
            click.set("worker")
    
            drop_worker = ttk.OptionMenu(frame, click,click.get(), *worker_names,style="White.TButton")
            drop_worker.grid(row=1, column=0,columnspan=2,pady=5)


            start_hour_var = StringVar()
            start_minute_var = StringVar()
            end_hour_var = StringVar()
            end_minute_var = StringVar()

            start_hour_label = Label(frame, text="Start Time:",bg="lightblue")
            start_hour_label.grid(row=2, column=0, padx=(0, 5),columnspan=2)
            start_hour_combo = ttk.Combobox(frame, textvariable=start_hour_var, values=[str(i).zfill(2) for i in range(9, 17)])
            start_minute_combo = ttk.Combobox(frame, textvariable=start_minute_var, values=["00", "15", "30", "45"])
            start_hour_combo.grid(row=3, column=0)
            start_minute_combo.grid(row=3, column=1, padx=(5, 0))

    
            end_hour_label = Label(frame, text="End Time:",bg="lightblue")
            end_hour_label.grid(row=4, column=0, padx=(0, 5),columnspan=2)
            end_hour_combo = ttk.Combobox(frame, textvariable=end_hour_var, values=[str(i).zfill(2) for i in range(9, 17)])
            end_minute_combo = ttk.Combobox(frame, textvariable=end_minute_var, values=["00", "15", "30", "45"])
            end_hour_combo.grid(row=5, column=0)
            end_minute_combo.grid(row=5, column=1, padx=(5, 0))

            btn_submit=ttk.Button(frame,text="Submit",command = submit)
            btn_submit.grid(row=6,column=0,columnspan=2,pady=5)

            btn_back = ttk.Button(frame, text="cancel", command=add_rota.destroy, style='Red.TButton')
            btn_back.grid(row=7,column=0,columnspan=2,pady=5)

        admin_menu.withdraw()
        
        rota = Toplevel()
        rota.title("Create staff Rota")
        rota.config(bg="lightblue")

        frame = Frame(rota,bg="lightblue")
        frame.grid(row=0, column=0, padx=20, pady=20)

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT * FROM rota")
        records = c.fetchall()
        conn.close()

        amount = len(records)

        entry_widgets = []
        


        def create_entry_widgets(records, frame, entry_widgets):
            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)


                    delete_button = ttk.Button(frame, text="Delete", style='Red.TButton',command=lambda idx=i:delete_record(idx))
                    delete_button.grid(row=(i+2), column=(len(record)+1), pady=3)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)



        def delete_record(index):

            confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to approve this holiday request?")
            if confirmation:

                availabilityID = records[index][0]
                

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                c.execute("DELETE FROM rota WHERE availabilityID=?", (availabilityID,))

    

                conn.commit()

                conn.close()

                rota.destroy()
                rotaview()


        create_entry_widgets(records, frame, entry_widgets)

        btn_addshift=ttk.Button(frame,text="Add Shift",command=add_shift)
        btn_addshift.grid(row=(amount+4),column=3,columnspan=2,pady=5)

        btn_back=ttk.Button(frame,text="Back",command=lambda:[rota.destroy(),admin_menu.deiconify()],style='Red.TButton')
        btn_back.grid(row=(amount+5),column=3,columnspan=2,pady=5)

    def service():

        def add_service():

            def submit():

                if not entry_service.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if not entry_hours.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if not entry_minutes.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if not entry_pounds.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if not entry_pennies.get():
                    messagebox.showerror("Error", "Please enter the job role.")
                    return
                
                if len(entry_description.get()) > 100:
                    messagebox.showerror("Error", "Description should not exceed 100 characters.")
                    return

                number_combo=("")

                for i in range(1,5):

                    number=str(random.randrange(0,9))
                    number_combo=str(number_combo+number)

                serviceID=("SV"+(number_combo))

                conn = sqlite3.connect("barbershop_bookings.db")
                c = conn.cursor()

                price = float(entry_pounds.get()) + float(entry_pennies.get()) / 100

        # Combine duration hours and minutes into a single duration in minutes
                duration_minutes = int(entry_hours.get()) * 60 + int(entry_minutes.get())

                c.execute("INSERT INTO services VALUES (:serviceID,:service_name,:service_description,:price,:duration)",
                        {
                            "serviceID":serviceID,
                            "service_name":entry_service.get(),
                            "service_description":entry_description.get(),
                            "price":price,
                            "duration":duration_minutes
                        })
                
                entry_service.delete(0, tk.END)
                entry_description.delete(0, tk.END)
                

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", "service has been added.")


                services.destroy()
                service()

            add_services=Toplevel()
            add_services.title("Add service Type")
            add_services.config(bg="lightblue")

            frame=tk.Frame(add_services,bg="lightblue")
            frame.grid(row=0,column=0,pady=20,padx=20)

            lbl_title=Label(frame,text="Add Service",font=14,bg="lightblue")
            lbl_title.grid(row=0,column=1,pady=10)

            lbl_service=Label(frame,text="Service",bg="lightblue")
            entry_service=Entry(frame)
            lbl_service.grid(row=1,column=0)
            entry_service.grid(row=1,column=1,columnspan=2)

            lbl_description=Label(frame,text="description",bg="lightblue")
            entry_description=Entry(frame)
            lbl_description.grid(row=2,column=0)
            entry_description.grid(row=2,column=1,columnspan=2)                         

            lbl_price = tk.Label(frame, text="Price (£)",bg="lightblue")
            lbl_price.grid(row=3, column=0)

            entry_pounds = tk.Spinbox(frame, from_=0, to=1000, increment=1)
            entry_pounds.grid(row=3, column=1)
            entry_pounds.delete(0, tk.END)
            entry_pounds.insert(0, "0")

            lbl_dot = tk.Label(frame, text=".",bg="lightblue")
            lbl_dot.grid(row=3, column=2)

            entry_pennies = tk.Spinbox(frame, from_=0, to=99, increment=1)
            entry_pennies.grid(row=3, column=3)
            entry_pennies.delete(0, tk.END)
            entry_pennies.insert(0, "0")

            # Spinboxes for hours and minutes
            lbl_duration = tk.Label(frame, text="Duration (HH:MM)",bg="lightblue")
            lbl_duration.grid(row=4, column=0)

            entry_hours = tk.Spinbox(frame, from_=0, to=24, increment=1)
            entry_hours.grid(row=4, column=1)
            entry_hours.delete(0, tk.END)
            entry_hours.insert(0, "0")

            lbl_colon = tk.Label(frame, text=":",bg="lightblue")
            lbl_colon.grid(row=4, column=2)

            entry_minutes = tk.Spinbox(frame, from_=0, to=45, increment=15)
            entry_minutes.grid(row=4, column=3)
            entry_minutes.delete(0, tk.END)
            entry_minutes.insert(0, "15")

            btn_submit=ttk.Button(frame,text="Submit",command = submit)
            btn_submit.grid(row=5,column=1,columnspan=2)

            btn_back = ttk.Button(frame, text="cancel", command=add_services.destroy, style='Red.TButton')
            btn_back.grid(row=6,column=1)

        

        admin_menu.withdraw()

        services=Toplevel()
        services.title("Add service Type")
        services.config(bg="lightblue")

        frame=tk.Frame(services,bg="lightblue")
        frame.grid(row=0,column=0,pady=20,padx=20)

        conn = sqlite3.connect("barbershop_bookings.db")
        c = conn.cursor()
        c.execute("SELECT * FROM services")
        records = c.fetchall()
        conn.close()

        amount = len(records)

        entry_widgets = []
        edit_buttons = []


        def create_entry_widgets(records, frame, entry_widgets):

            max_widths = [10] * len(records[0])  
    
    
            for record in records:
                for j, value in enumerate(record):
                    max_widths[j] = max(max_widths[j], len(str(value)))

            
            for i, record in enumerate(records):
                entry_widgets_row = []
                for j, value in enumerate(record):
                    entry = ttk.Entry(frame)
                    entry.insert(0, value)
                    entry.grid(row=(i+2), column=(j+1), pady=3)
                    entry.config(state="disabled")
                    entry_widgets_row.append(entry)

                    entry.config(width=max(20, max_widths[j] + 2))  

                    edit_button = ttk.Button(frame, text="Edit", command=lambda idx=i: edit_record(idx))
                    edit_button.grid(row=(i+2), column=(len(record)+1), pady=3)
                    edit_buttons.append(edit_button)

                    delete_button = ttk.Button(frame, text="Delete", style='Red.TButton',command=lambda idx=i:delete_record(idx))
                    delete_button.grid(row=(i+2), column=(len(record)+2), pady=3)

                entry_widgets.append(entry_widgets_row)

            for i in range(1, amount + 1):
                label = tk.Label(frame, text=str(i),bg="lightblue")
                label.grid(row=i+1, column=0, pady=3)

            def edit_record(index):

                def submit_changes():
        # Retrieve updated values from entry widgets
                    updated_service_name = entry_service.get()
                    updated_description = entry_description.get()
                    updated_price = entry_price.get()
                    updated_duration = entry_duration.get()

                    # Update the service details in the database
                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()
                    c.execute("UPDATE services SET service_name=?, service_description=?, service_price=?, service_duration=? WHERE serviceID=?",
                            (updated_service_name, updated_description, updated_price, updated_duration, serviceID))
                    conn.commit()
                    conn.close()

                    messagebox.showinfo("Success", "Service details updated successfully.")

                    # Close the edit window
                    edit_window.destroy()

                    # Refresh the service view to reflect the changes
                    services.destroy()
                    service()


                edit_window = tk.Toplevel()
                edit_window.title("Edit Service Details")
                edit_window.config(bg="lightblue")

                frame = tk.Frame(edit_window, bg="lightblue")
                frame.grid(row=0, column=0, padx=20, pady=20)

                # Retrieve the current service details
                current_service = records[index]
                serviceID = current_service[0]
                current_service_name = current_service[1]
                current_service_description = current_service[2]
                current_service_price = current_service[3]
                current_service_duration = current_service[4]

                lbl_id = tk.Label(frame, text="Service ID", bg="lightblue")
                lbl_id.grid(row=1, column=0)
                entry_serviceID = tk.Entry(frame)
                entry_serviceID.grid(row=1, column=1)
                entry_serviceID.insert(0, serviceID)
                entry_serviceID.config(state="disabled")  # Service ID cannot be edited

                lbl_service = tk.Label(frame, text="Service Name", bg="lightblue")
                lbl_service.grid(row=2, column=0)
                entry_service = tk.Entry(frame)
                entry_service.grid(row=2, column=1)
                entry_service.insert(0, current_service_name)

                lbl_description = tk.Label(frame, text="Description", bg="lightblue")
                lbl_description.grid(row=3, column=0)
                entry_description = tk.Entry(frame)
                entry_description.grid(row=3, column=1)
                entry_description.insert(0, current_service_description)

                lbl_price = tk.Label(frame, text="Price (£)", bg="lightblue")
                lbl_price.grid(row=4, column=0)
                entry_price = tk.Entry(frame)
                entry_price.grid(row=4, column=1)
                entry_price.insert(0, current_service_price)

                lbl_duration = tk.Label(frame, text="Duration (minutes)", bg="lightblue")
                lbl_duration.grid(row=5, column=0)
                entry_duration = tk.Entry(frame)
                entry_duration.grid(row=5, column=1)
                entry_duration.insert(0, current_service_duration)

                btn_submit = ttk.Button(frame, text="Submit Changes", command=submit_changes)
                btn_submit.grid(row=6, column=1)

                btn_cancel=ttk.Button(frame,text="Cancel", style='Red.TButton',command=edit_window.destroy)
                btn_cancel.grid(row=7,column=1)



           

            def delete_record(index):

                confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to remove this service?")
                if confirmation:

                    serviceID = records[index][0]
                    

                    conn = sqlite3.connect("barbershop_bookings.db")
                    c = conn.cursor()

                    c.execute("DELETE FROM services WHERE serviceID=?", (serviceID,))

                    conn.commit()

                    conn.close()

                    messagebox.showinfo("Decline", "service has been removed.")


                    services.destroy()
                    service()


        create_entry_widgets(records, frame, entry_widgets)



        btn_addservice=ttk.Button(frame,text="add service",command = add_service)
        btn_addservice.grid(row=(amount+2),column=3,columnspan=2)

        btn_back=ttk.Button(frame,text="Back",command=lambda:[services.withdraw(),admin_menu.deiconify()],style='Red.TButton')
        btn_back.grid(row=(amount+3),column=3,columnspan=2)

    def analytics():

        def calculate_revenue():


            conn = sqlite3.connect("barbershop_bookings.db")
            c = conn.cursor()

            selected_date = cal.selection_get()

                # Retrieve bookings for the selected date where paid is TRUE
            c.execute("SELECT amount_due FROM bookings JOIN payments ON bookings.bookingID = payments.bookingID WHERE date = ? AND paid = ?", (selected_date, True))
            bookings = c.fetchall()

            if not bookings:
                conn.close()
                messagebox.showinfo("Revenue", f"No paid shifts found for {selected_date}. Revenue: £0")
            else:
                


                total_revenue = sum(amount[0] for amount in bookings)

                conn.close()

                messagebox.showinfo("Revenue", f"Total revenue for {selected_date}: {total_revenue}")


        analytics=tk.Toplevel()
        analytics.title("Analytics")
        analytics.config(bg="lightblue")

        frame=Frame(analytics,bg="lightblue")
        frame.grid(row=0,column=0,padx=20,pady=20)

        cal = Calendar(frame, selectmode="day", year=datetime.datetime.now().year, month=datetime.datetime.now().month, day=datetime.datetime.now().day)
        cal.grid(row=1, column=1, padx=5, pady=5)

        btn_submit=ttk.Button(frame,text="Submit",command=calculate_revenue)
        btn_submit.grid(row=2,column=1)

        btn_back=ttk.Button(frame,text="back",command=lambda:[analytics.destroy(),admin_menu.deiconify()],style="Red.TButton")
        btn_back.grid(row=3,column=1)

    main_menu.withdraw() #withdraws main menu window

    admin_menu=Toplevel() #creates admin menu window
    admin_menu.title("Admin Menu") #titles window "admin menu"
    admin_menu.config(bg="lightblue") # sets window to lightblue

    frame = tk.Frame(admin_menu,bg="lightblue") #creates frame in admin menu with a lightblue background
    frame.grid(row=0,column=0,padx=20, pady=20) #places frame

    lbl_addstaff=tk.Label(frame,text="Admin Menu",font=13,bg="lightblue")# creates label with light blue background with text "admin menu"
    lbl_addstaff.grid(row=0,column=1) #places label

    btn_rota=ttk.Button(frame,text="create Rota",command = rotaview) #takes user  to create rota menu
    btn_rota.grid(row=1,column=1,padx=5,pady=5,ipadx=20,ipady=20)

    btn_stf_details=ttk.Button(frame,text="Staff Details",command=staff_details)#takes user to staff details menu
    btn_stf_details.grid(row=1,column=0,pady=5,padx=5,ipady=20,ipadx=20)

    btn_back=ttk.Button(frame,text="Back",command=lambda:[admin_menu.destroy(),main_menu.deiconify()],style="Red.TButton")
    btn_back.grid(row=3,column=1,padx=5,pady=5,ipady=20,ipadx=20)

    btn_analytics=ttk.Button(frame,text="business analytics",command = analytics)
    btn_analytics.grid(row=2,column=0,ipady=20,ipadx=20,padx=5,pady=5)

    btn_services=ttk.Button(frame,text="services",command=service)
    btn_services.grid(row=2,column=1,padx=5,pady=5,ipady=20,ipadx=20)

    btn_type=ttk.Button(frame,text="type",command=type)
    btn_type.grid(row=2,column=2,padx=5,pady=5,ipady=20,ipadx=20)

    btn_holiday=ttk.Button(frame,text="Holiday",command=holiday)
    btn_holiday.grid(row=1,column=2,padx=5,pady=5,ipadx=20,ipady=20)


################################ MAIN MENU #######################################################################

main_menu=Tk() #Creates window main_menu

create_database() #calls subroutine to create database and tables

def close():
    main_menu.destroy()


main_menu.title("Main Menu")  #titles the window
#main_menu.geometry("300x250")
main_menu.config(bg="lightblue") # changes colour of window to light blue

frame = tk.Frame(main_menu,bg="lightblue") #creates a frame in main_menu
frame.grid(row=0,column=0,padx=20, pady=20) # places frame at position row 0 and column 0

style = ttk.Style()
style.theme_use('alt')

style.configure('TButton', background = 'orange', foreground = 'black', width = 20, borderwidth=1, focusthickness=3, focuscolor='none')

style.configure('Red.TButton', background = 'red', foreground = 'black', width = 20, borderwidth=1, focusthickness=3, focuscolor='none')

style.configure("White.TButton",background="white",foreground="black")

lbl_mainmenu=Label(frame,text = "Main Menu",font=13,bg="lightblue") # creates label titled "Main Menu" with font 13 and a background colour of light blue
lbl_mainmenu.grid(row=0,column=0) # places lbl_mainmenu at row 0 and column 0

btn_customer=ttk.Button(frame,text = "Customer Login", command = customer_login)
btn_customer.grid(row=1,column=0,ipadx=20,ipady=20,pady=5)

btn_staff=ttk.Button(frame,text="Staff / Admin Login",command = staff_login)
btn_staff.grid(row=2,column=0,ipadx=20,ipady=20,pady=5)

btn_off=ttk.Button(frame,text="Shut Down",command=close,style="Red.TButton")
btn_off.grid(row=3,column=0)


main_menu.mainloop()