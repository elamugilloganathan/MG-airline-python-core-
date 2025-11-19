import tkinter as tk
from logging import exception
from tkinter import Place, messagebox
from tkinter import ttk
from tkcalendar import Calendar
import pymysql as ms
import time
from PIL import Image, Image,ImageTk
# import pywhatkit as pk
# import datetime
# import time
# import pyautogui as pgi
# from click import command


def switch_page(pg):  #------------------> function used for switch page
    pg.tkraise()


def connect_db():     #------------------> function used for Connect to Database
    return ms.connect(host='localhost', user='root', password='Elamugilsm12', database='MG_AIRLINE')
print(" Successfully connected to database")




def register():    #------------------> function used for Showcasing popup message (Register page)
    name, email, phone, password = rg_name.get(), rg_email.get(), rg_phone.get(), rg_Password.get()
    if not all([name, email, phone, password]):
        messagebox.showerror("Error", "All fields are required !")
        return
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("INSERT INTO passengers(name,email,phone,password) VALUES(%s,%s,%s,%s)",
                    (name,email,phone,password))      #------------------> Used for creating Tabel in database
        db.commit()
        db.close()
        messagebox.showinfo("Success!", "Registered Successfully😊🛫")
        switch_page(log)
    except ms.err.IntegrityError:
        messagebox.showerror("Error", "Email already registered")
    except Exception as e:
        messagebox.showerror("Error", str(e))



def login():    #------------------> function used for Showcasing popup message (Login  page)
    email, password = log_email.get(), log_pass.get()
    if not all([email, password]):
        messagebox.showerror("Error","Fill all the required fields")
        return
    try:
        db = connect_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM passengers WHERE email=%s AND password=%s", (email,password)) #------------------> Used for Checking the entered email and password is same as database
        user = cur.fetchone()
        db.close()
        if user:
            messagebox.showinfo("Success", "Login Successful😊🛫")
            switch_page(dg)
        else:
            messagebox.showerror("Error", "Invalid credentials")
    except Exception as e:
        messagebox.showerror("Error", str(e))

main=tk.Tk()
main.geometry('1366x768')
main.title("MG AIRLINE")
main.configure(background="blue")



tk.Label(main,text="MG AIRLINE",bg="gray",foreground="white",font=("Arial bold",40)).place(x=600,y=300)
container=tk.Frame(main)
container.place(x=0,y=0,width=1366,height=768)
container.config(background="blue")
tk.Label(container,text="container page",background="blue",foreground="white",font=("Arial bold",40)).place(x=600,y=300)




rg=tk.Frame(container,background="lightblue")
log=tk.Frame(container,background="purple")
dg=tk.Frame(container,background="green")
sub=tk.Frame(container,background="green")
inp=tk.Frame(container,background="green")
ebp=tk.Frame(container,background="green")


for pg in [rg,log,dg,sub,inp,ebp]:
    pg.place(x=0,y=0,width=1366,height=768)



#Register page                     ************************************

rg_img = Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
rg_img = rg_img.resize((1366, 768))
rg_photo = ImageTk.PhotoImage(rg_img)
rg_label = tk.Label(rg, image=rg_photo)
rg_label.place(x=0, y=0, relwidth=1, relheight=1)
logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((350,350))
pic2=ImageTk.PhotoImage(logo_img)
tk.Label(rg, image=pic2).place(x=100, y=100)


tk.Label(rg, text="Register Page", bg="white",foreground="blue", font=("Arial",35)).place(x=450,y=10)
l_name=tk.Label(rg,text="Name:")
l_name.place(x=500,y=150)
l_name.configure(background="light blue",foreground="blue",font=("Arial bold",25))


rg_name=tk.Entry(rg)
rg_name.place(x=690,y=150,width=300)
rg_name.configure(background="light blue",font=("Arial bold",25))
tk.Label(rg,text="Phone :",background="light blue",foreground="blue",font=("Arial bold",25)).place(x=500,y=220)
rg_phone=tk.Entry(rg,background="light blue",font=("Arial bold",25))
rg_phone.place(x=690,y=220,width=300)
tk.Label(rg,text="Email:",background="light blue",foreground="blue",font=("arial bold",25)).place(x=500,y=290)
rg_email=tk.Entry(rg,background="light blue",font=("Arial bold",25))
rg_email.place(x=690,y=290,width=300)
tk.Label(rg,text="Password:",background="light blue",foreground="blue",font=("Arial bold",25)).place(x=500,y=360)
rg_Password=tk.Entry(rg,show="*",background="light blue",font=("Arial bold",25))
rg_Password.place(x=690,y=360,width=300)
tk.Label(rg, text="🛫WELCOME TO MG AIRLINE 🛬🌍", bg="white",foreground="blue", font=("Arial",25)).place(x=60,y=500)
tk.Button(rg, text="Login", background="red", font=("times roman",18),
          command=lambda:switch_page(log)).place(x=550, y=620)
tk.Button(rg, text="Register", background="blue", font=("times roman",18),
          command=register).place(x=650, y=620)

#Login page              *************************************************         Login page
log_img = Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
log_img = rg_img.resize((1366, 768))
log_photo = ImageTk.PhotoImage(log_img)
log_label = tk.Label(log, image=log_photo)
log_label.place(x=0, y=0, relwidth=1, relheight=1)

logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((350,350))
pic3=ImageTk.PhotoImage(logo_img)
tk.Label(log, image=pic3).place(x=100, y=100)


tk.Label(log, text="Login page", bg="white",foreground="blue", font=("Arial",35)).place(x=500,y=10)

tk.Label(log,text="Email Id:",background="light blue",foreground="blue",font=("Arial bold",25)).place(x=500,y=220)

log_email=tk.Entry(log,background="light blue",font=("Arial bold",25))
log_email.place(x=690,y=220,width=300)

tk.Label(log,text="Password:",bg="light blue",foreground="blue",font=("Arial bold",25)).place(x=500,y=300)
log_pass=tk.Entry(log,show="*",background="light blue",font=("Arial bold",25))
log_pass.place(x=690,y=300,width=300)
tk.Label(log, text="🛫WELCOME TO MG AIRLINE 🛬🌍", bg="white",foreground="blue", font=("Arial",25)).place(x=60,y=500)
tk.Button(log,text="Back",background="blue",font=("times roman",17),command=lambda:switch_page(rg)).place(x=520,y=620)
tk.Button(log, text="Submit", background="blue", font=("times roman",17),
          command=login).place(x=640, y=620)







                   #***********************dashboard page(booking page)********************************
bg_img = Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
bg_img = bg_img.resize((1366, 768))
bg_photo = ImageTk.PhotoImage(bg_img)
bg_label = tk.Label(dg, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((150,150))
pic4=ImageTk.PhotoImage(logo_img)
tk.Label(dg, image=pic4).place(x=1200, y=0)



tk.Label(dg, text="BOOK A FLIGHT", bg="white",foreground="blue", font=("Arial bold",35)).place(x=450,y=40)
tk.Label(dg,text="HI.Where would you like to goo!",bg="blue",foreground="white",font=("Arial",25)).place(x=420,y=150)
depart_city=ttk.Combobox(dg,values=["Chennai(MAA)","Bengaluru(BLR)","Coimbatore(CJB)","Tiruchirappalli(TRZ)","Hyderabad(HYD)","Thiruvananthapuram(TRV)","Cochin(COK)","Madurai(IXM)","Mumbai(BOM)","Delhi(DEL)"],font=("Arial",17))
depart_city.place(x=130,y=320)
tk.Label(dg,text="Select Departure city👇🛫",bg="white",foreground="blue",font=("Arial",30)).place(x=60,y=250)
tk.Label(dg,text="Select Arrival city👇🛫",bg="white",foreground="blue",font=("Arial",30)).place(x=900,y=250)
arraival_city=ttk.Combobox(dg,values=["London(LHR)","Singapore(SIN)","Doha(DOH)","Paris(CDG)","Hong Kong(HGK)","Dubai(DXB)","New York(JFK)","san fancisco(SFO)","Tokyo(NRT)","Munich(MUC)","Colombo(CMB)","Jaffna[Yazhlpaanam](JAF)","Kuala Lumpur(KUL)" ],font=("Arial",17))
arraival_city.place(x=950,y=320)
tk.Label(dg,text=" No of Passengers: ",bg="white",foreground="blue",font=("Arial",18)).place(x=440,y=450)
no_passengers=ttk.Spinbox( dg,from_=1, to=10,width=30,)
no_passengers.place(x=670,y=460)
from tkinter import messagebox

                     # **********************VALID ROUTES*****************************************
valid_routes = {
    "Chennai(MAA)": ["London(LHR)","Singapore(SIN)","Doha(DOH)","Paris(CDG)","Hong Kong(HGK)","Dubai(DXB)","Munich(MUC)","Colombo(CMB)","Jaffna[Yazhlpaanam](JAF)","Mumbai(BOM)","Delhi(DEL)","Kuala Lumpur(KUL)"],
    "Bengaluru(BLR)": ["London(LHR)", "Singapore(SIN)", "Dubai(DXB)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)", "New York(JFK)", "Tokyo(NRT)", "Paris(CDG)", "Munich(MUC)","san fancisco(SFO)","Kuala Lumpur(KUL)"],
    "Coimbatore(CJB)": ["Singapore(SIN)", "Dubai(DXB)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)"],
    "Tiruchirappalli(TRZ)": ["Singapore(SIN)", "Dubai(DXB)","Colombo(CMB)","Jaffna[Yazhlpaanam](JAF)","Mumbai(BOM)","Delhi(DEL)","Kuala Lumpur(KUL)"],
    "Hyderabad(HYD)": ["London(LHR)", "Dubai(DXB)", "Doha(DOH)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)","Kuala Lumpur(KUL)"],
    "Thiruvananthapuram(TRV)": ["Dubai(DXB)", "Singapore(SIN)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)","Kuala Lumpur(KUL)","Doha(DOH)"],
    "Cochin(COK)": ["Dubai(DXB)", "Singapore(SIN)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)","London(LHR)","Kuala Lumpur(KUL)"],
    "Madurai(IXM)": ["Singapore(SIN)","Colombo(CMB)","Mumbai(BOM)","Delhi(DEL)","Dubai(DXB)"],
    "Mumbai(BOM)": ["London(LHR)", "New York(JFK)", "Dubai(DXB)", "Paris(CDG)","Colombo(CMB)","san fancisco(SFO)","Tokyo(NRT)","Kuala Lumpur(KUL)"],
    "Delhi(DEL)": ["Singapore(SIN)", "Dubai(DXB)","London(LHR)", "New York(JFK)", "Tokyo(NRT)", "Paris(CDG)", "Munich(MUC)","Colombo(CMB)","san fancisco(SFO)","Kuala Lumpur(KUL)"]
}
                          #**********************ROUTE PRICE *****************************************(Dictinory)
route_prices = {
    ("Chennai(MAA)", "London(LHR)"): 49999,
    ("Bengaluru(BLR)", "London(LHR)"): 49999,
    ("Mumbai(BOM)", "London(LHR)"): 49999,
    ("Delhi(DEL)", "London(LHR)"): 49999,
("Cochin(COK)", "London(LHR)"): 49999,
("Hyderabad(HYD)", "London(LHR)"): 49999,
    #singapore

    ("Bengaluru(BLR)", "Singapore(SIN)"): 19999,
    ("Coimbatore(CJB)", "Singapore(SIN)"): 19999,
    ("Tiruchirappalli(TRZ)", "Singapore(SIN)"): 19999,
    ("Thiruvananthapuram(TRV)", "Singapore(SIN)"): 19999,
    ( "Madurai(IXM)", "Singapore(SIN)"): 19999,
    ("Cochin(COK)", "Singapore(SIN)"): 19999,
    ("Delhi(DEL)", "Singapore(SIN)"): 19999,
    ("Mumbai(BOM)", "New York(JFK)"): 59999,
    ("Coimbatore(CJB)", "Dubai(DXB)"): 16999,
    ("Chennai(MAA)", "Dubai(DXB)"): 16999,
    ("Bengaluru(BLR)", "Dubai(DXB)"): 16999,
    ("Tiruchirappalli(TRZ)", "Dubai(DXB)"): 18999,
("Thiruvananthapuram(TRV)", "Dubai(DXB)"): 16999,
("Cochin(COK)", "Dubai(DXB)"): 16999,
("Madurai(IXM)", "Dubai(DXB)"): 16999,
("Mumbai(BOM)", "Dubai(DXB)"): 16999,
("Delhi(DEL)", "Dubai(DXB)"): 16999,
    #doha
("Thiruvananthapuram(TRV)", "Doha(DOH)"): 12999,
("Cochin(COK)", "Doha(DOH)"): 12999,
("Mumbai(BOM)", "Doha(DOH)"): 15999,
("Delhi(DEL)", "Doha(DOH)"): 15999,
    ("Chennai(MAA)", "Doha(DOH)"): 15999,
    ("Bengaluru(BLR)", "Doha(DOH)"): 15999,
    ("Hyderabad(HYD)", "Doha(DOH)"): 15999,
("Tiruchirappalli(TRZ)", "Doha(DOH)"): 16999,
    #"Paris(CDG)
("Chennai(MAA)", "Paris(CDG)"): 49999,
    ("Bengaluru(BLR)", "London(LHR)"): 49999,
    ("Mumbai(BOM)", "London(LHR)"): 49999,
    ("Delhi(DEL)", "London(LHR)"): 49999,
("Cochin(COK)", "London(LHR)"): 49999,
("Hyderabad(HYD)", "London(LHR)"): 49999,


}


def valid_flight_details():          #------------------> function used for Showcasing popup message where  arr and dep are same and the not available code
    dep = depart_city.get()
    arr = arraival_city.get()
    pax = no_passengers.get()

    # 🔍 Validation 1: Check if cities selected
    if not dep or not arr:
        messagebox.showerror("Error", "Please select both Departure and Arrival cities!")
        return

    # 🔍 Validation 2: Check if route is valid
    if dep not in valid_routes or arr not in valid_routes[dep]:
        messagebox.showerror("Invalid Route", f"No flights available from {dep} to {arr}.")
        return

    # 🔍 Validation 3: Same city check
    if dep == arr:
        messagebox.showerror("Invalid Route", "Departure and Arrival cannot be the same.")
        return

    # ✅ If all checks pass
    print(f"✅ Selected Route Selected: {dep} → {arr},")
    switch_page(sub)

def fromto_flight_details():
    dep = depart_city.get()
    arr = arraival_city.get()
    print("Departure City:", dep)
    print("Arrival City:", arr)
    switch_page(sub)

tk.Button(dg,text="Back◀",background="blue",font=("times roman",20),command=lambda:switch_page(log)).place(x=565,y=600)
tk.Button(dg, text="Next▶", background="blue", font=("time roman",20),
          command=valid_flight_details).place(x=680, y=600)








#submit (date meal)page ***********************************************************************************
sub_img = Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
sub_img = sub_img.resize((1366, 768))
sub_photo = ImageTk.PhotoImage(bg_img)
sub_label = tk.Label(sub, image=bg_photo)
sub_label.place(x=0, y=0, relwidth=1, relheight=1)
logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((150,150))
pic1=ImageTk.PhotoImage(logo_img)



tk.Label(sub, image=pic1).place(x=1200, y=0)
tk.Label(sub, text="BOOK A FLIGHT", bg="white",foreground="blue", font=("Arial bold",35)).place(x=450,y=40)

depart_date=Calendar( sub,date_pattern='dd/mm/yyyy')
depart_date.place(x=390,y=200)
tk.Label(sub, text="select the date of departure: ", bg="white",foreground="blue", font=("Times roman",20)).place(x=0,y=230)
meal_choice = tk.StringVar(value="Veg Meal")
tk.Label(sub, text="select the In flight complementary meal: ", bg="white",foreground="blue", font=("Times roman",20)).place(x=0,y=450)
veg_meal = ttk.Radiobutton(sub, text="Veg Meal", value="Veg Meal", variable=meal_choice).place(x=530,y=460)
nonveg_meal = ttk.Radiobutton(sub, text="Non-Veg Meal", value="Non-Veg Meal", variable=meal_choice).place(x=700,y=460)



tk.Label(sub, text="Flight Class: ", bg="white", foreground="blue", font=("Times roman", 20)).place(x=820, y=300)
flight_class = ttk.Combobox(sub, values=["Economy class"], font=("Arial ", 20))
flight_class.place(x=1000, y=300)
flight_class.current(0)
flight_class.config(state="readonly")







def datemeal_submit():
    meal = meal_choice.get()
    date = depart_date.get_date()



def finalticket_submit():
    global ticket_details
    dep = depart_city.get()
    arr = arraival_city.get()
    pax = int(no_passengers.get())
    date = depart_date.get_date()
    meal = meal_choice.get()

    # Lookup price per ticket
    price = route_prices.get((dep, arr), 0)  # Default 0 if not found
    total_price = price * pax if price else "N/A"

    ticket_details = {

        "Price per Ticket": price if price else "Not Available",
        "Total Price": total_price
    }


tk.Button(sub,text="Back◀",background="blue",font=("times roman",20),command=lambda:switch_page(dg)).place(x=565,y=600)
tk.Button(sub, text="Next▶", background="blue", font=("time roman",20),
          command=lambda: [datemeal_submit(), finalticket_submit(), switch_page(inp)]).place(x=680, y=600)




#Information page(inp) *********************             ********************************************************
inp_img = Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
inp_img = inp_img.resize((1366, 768))
inp_photo = ImageTk.PhotoImage(inp_img)
inp_label = tk.Label(inp, image=inp_photo)
inp_label.place(x=0, y=0, relwidth=1, relheight=1)
logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((150,150))
pic9=ImageTk.PhotoImage(logo_img)
tk.Label(inp, image=pic9).place(x=1200, y=0)

tk.Label(inp, text="Passenger Information", bg="white", foreground="blue", font=("Arial bold", 35)).place(x=400, y=15)

# Full Name
tk.Label(inp, text="Full Name:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=100)
full_name_entry = tk.Entry(inp, font=("Arial", 20))
full_name_entry.place(x=450, y=100, width=400)

# Email
tk.Label(inp, text="Valid Email:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=160)
email_entry = tk.Entry(inp, font=("Arial", 20))
email_entry.place(x=450, y=160, width=400)

# Phone Number
tk.Label(inp, text="Phone Number:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=220)
phone_entry = tk.Entry(inp, font=("Arial", 20))
phone_entry.place(x=450, y=220, width=400)

# Passport Number
tk.Label(inp, text="Passport Number:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=280)
passport_entry = tk.Entry(inp, font=("Arial", 20))
passport_entry.place(x=450, y=280, width=400)

# Age
tk.Label(inp, text="Age:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=340)
age_entry = tk.Entry(inp, font=("Arial", 20))
age_entry.place(x=450, y=340, width=100)

# Gender
tk.Label(inp, text="Gender:", bg="white", foreground="blue", font=("Arial", 20)).place(x=200, y=400)
gender_var = tk.StringVar(value="Male")
tk.Radiobutton(inp, text="Male", variable=gender_var, value="Male", font=("Arial", 18)).place(x=400, y=400)
tk.Radiobutton(inp, text="Female", variable=gender_var, value="Female", font=("Arial", 18)).place(x=500, y=400)

def submit_info():
    info = {
        "Full Name": full_name_entry.get(),
        "Email": email_entry.get(),
        "Phone": phone_entry.get(),
        "Passport Number": passport_entry.get(),
        "Age": age_entry.get(),
        "Gender": gender_var.get(),
        "Departure City": depart_city.get(),
        "Arrival City": arraival_city.get(),
        "Meal Choice": meal_choice.get(),
        "No of Passengers": int(no_passengers.get()),
        "Date of Departure": depart_date.get_date(),

    }


    # ----------------------------->Simple validation
    if not all(info.values()):
        messagebox.showerror("Error", "All fields are required!")
        return

    print("Passenger Info Submitted:")
    for k, v in info.items():
        print(f"{k}: {v}")

    messagebox.showinfo("Success", "Information Submitted Successfully!")

tk.Button(inp, text="Submit", font=("Arial", 16), bg="light green", fg="white", command=submit_info).place(x=550, y=500)


tk.Button(inp,text="Back◀",background="blue",font=("times roman",20),command=lambda:switch_page(sub)).place(x=565,y=600)
tk.Button(inp, text="Next▶", background="blue", font=("times roman", 20),
          command=lambda: [submit_info(), finalticket_submit(), update_ebp(), switch_page(ebp)]).place(x=680, y=600)

# ================= Passenger Info Page (inp) ==================
def submit_info():
    global passenger_info
    passenger_info = {
        "Full Name": full_name_entry.get(),
        "Email": email_entry.get(),
        "Phone": phone_entry.get(),
        "Passport Number": passport_entry.get(),
        "Age": age_entry.get(),
        "Gender": gender_var.get(),
        "Departure City": depart_city.get(),
        "Arrival City": arraival_city.get(),
        "Meal Choice": meal_choice.get(),
        "No of Passengers": int(no_passengers.get()),
        "Date of Departure": depart_date.get_date(),
    }

    # Validate all fields
    if not all(passenger_info.values()):
        messagebox.showerror("Error", "All fields are required!")
        return

    # Debug print
    print("Passenger Info Submitted:")
    for k, v in passenger_info.items():
        print(f"{k}: {v}")

    messagebox.showinfo("Success", "Passenger Information Submitted!")
    update_ebp()  # Update boarding pass details
    switch_page(ebp)  # Move to e-boarding pass page






#e-boarding pass page (ebp)
ebp_img=Image.open(r"C:\Users\ASUS\Downloads\cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI0LTExL3Jhd3BpeGVsX29mZmljZV8zMF9hYnN0cmFjdF9ncmFkaWVudF93aGl0ZV9iYWNrZ3JvdW5kX3ZlY3Rvcl9wcl9kZGY3ZTJiNC0wMjU3LTRjMTUtOWFjNS0xMmQwZTA0N2E4MWYuanBn.webp")
ebp_img = ebp_img.resize((1366, 768))
ebp_photo = ImageTk.PhotoImage(ebp_img)
ebp_label = tk.Label(ebp, image=ebp_photo)
ebp_label.place(x=0, y=0, relwidth=1, relheight=1)
logo=Image.open(r"C:\Users\ASUS\Downloads\27Sep24 Simon  Free Upload  .png")
logo_img=logo.resize((150,150))
pic12=ImageTk.PhotoImage(logo_img)
tk.Label(ebp, image=pic12).place(x=1200, y=0)
# Store passenger info globally
passenger_info = {}

def submit_info():
    global passenger_info
    passenger_info = {
        "Full Name": full_name_entry.get(),
        "Email": email_entry.get(),
        "Phone": phone_entry.get(),
        "Passport Number": passport_entry.get(),
        "Age": age_entry.get(),
        "Gender": gender_var.get(),
        "Departure City": depart_city.get(),
        "Arrival City": arraival_city.get(),
        "Meal Choice": meal_choice.get(),
        "No of Passengers": int(no_passengers.get()),
        "Date of Departure": depart_date.get_date(),
    }
def update_ebp():
    """Display the E-Boarding Pass in a centered card layout."""
    for widget in ebp.winfo_children():
        widget.destroy()

    ebp.configure(bg="white")
    tk.Label(
        ebp,
        text="✈️ E-BOARDING PASS ✈️",
        font=("Arial Bold", 35),
        bg="white",
        fg="blue"
    ).pack(pady=20)

    # Main card frame
    card = tk.Frame(ebp, bg="white", padx=30, pady=30, relief="solid", bd=2)
    card.pack(pady=20)

    all_details = {
        **passenger_info,
        "Price per Ticket": ticket_details.get("Price per Ticket", "N/A"),
        "Total Price": ticket_details.get("Total Price", "N/A")
    }

    # Show fields in neat rows
    for key, value in all_details.items():
        row = tk.Frame(card, bg="white")
        row.pack(fill="x", pady=5)

        tk.Label(
            row, text=f"{key}:", font=("Arial Bold", 16),
            width=20, anchor="w", bg="white", fg="blue"
        ).pack(side="left")
        tk.Label(
            row, text=str(value), font=("Arial", 16),
            anchor="w", bg="white"
        ).pack(side="left")

    # Button row
    btn_frame = tk.Frame(ebp, bg="white")
    btn_frame.pack(pady=20)
    tk.Button(ebp, text="Back◀", font=("Arial", 14), bg="blue",
              width=10, command=lambda: switch_page(inp)).place(x=300,y=600)
    tk.Button(ebp, text="Exit", font=("Arial", 14), bg="red",
              width=10, command=main.quit).place(x=900, y=600)





rg.tkraise()
main.mainloop()









