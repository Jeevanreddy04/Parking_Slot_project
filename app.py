from flask import Flask, render_template, request, redirect, flash, url_for, session
import MySQLdb

import colorama

from termcolor import colored

IMAGES_FOLDER = ''
slots=""
app = Flask(__name__)
app.secret_key = "secret key"
app.config['IMAGES_FOLDER'] = IMAGES_FOLDER

@app.route('/')
@app.route("/index")
def index():
    return render_template('index.html')

def park_vehicle(vtype,vnumber,rows,columns,r,c):
        colorama.init()
        session["rows"]=rows
        session["cols"]=columns
        session["rows1"] = r
        session["cols1"] = c

        if(vtype=="Car"):
            vehicle_type =1
        elif (vtype == "Bike"):
            vehicle_type = 2
        elif (vtype == "Truck"):
            vehicle_type = 3

        if vehicle_type not in [1, 2, 3]:
            raise ValueError("Invalid vehicle type specified")

        vehicle_number = vnumber
        if not vehicle_number:
            raise ValueError("Vehicle name plate cannot be empty.")

        vehicle = Vehicle(vehicle_type, vnumber)
        slots = get_slots(rows, columns)
        count = 0
        for row in slots:
            for slot in row:
                if slot.is_empty:
                    count += 1
        print(count)
        #print(colored(f"Slots available: {get_slot_count()}\n", "yellow"))
        #show_layout()
        columns = session["cols"]
        rows = session["rows"]
        print("row: ", rows)
        col = session["cols1"]
        row = session["rows1"]
        col_info = [f'<{col}>' for col in range(1, columns + 1)]
        print(colored(f"|{''.join(col_info)}|columns", "yellow"))

        print_border(text="rows")

        for i, row in enumerate(slots, 1):
            string_to_printed = "|"
            for j, col in enumerate(row, 1):
                string_to_printed += colored(f"[{col.vehicle if col.vehicle else ' '}]",
                                             "red" if col.vehicle else "green")
            string_to_printed += colored(f"|<{i}>", "cyan")
            print(string_to_printed)

        print_border()


        col = c
        if col <= 0 or col > c:
            raise ValueError("Invalid row or column number specified")

        row = r
        if row <= 0 or row > r:
            raise ValueError("Invalid row number specified")


        slot = slots[row - 1][col - 1]
        slot.vehicle = vehicle
        col_info = [f'<{col}>' for col in range(1, columns + 1)]
        print(colored(f"|{''.join(col_info)}|columns", "yellow"))

        print_border(text="rows")

        for i, row in enumerate(slots, 1):
            string_to_printed = "|"
            for j, col in enumerate(row, 1):
                string_to_printed += colored(f"[{col.vehicle if col.vehicle else ' '}]",
                                             "red" if col.vehicle else "green")
            string_to_printed += colored(f"|<{i}>", "cyan")
            print(string_to_printed)

        print_border()


class Vehicle:

        def __init__(self, v_type, v_number):
            self.v_type = v_type
            self.v_number = v_number
            self.vehicle_types = {1: 'c', 2: 'b', 3: 't'}
        def __str__(self):
            return self.vehicle_types[self.v_type]


class Slot:

        def __init__(self):
            self.vehicle = None

        def is_empty(self):
            return self.vehicle is None


def remove_vehicle():
        vehicle_number = input("Enter the vehicle number that needs to be removed from parking slot: ")
        if not vehicle_number:
            raise ValueError("Vehicle number is required.")
        slots=session["s"]
        for row in slots:
            for slot in row:
                if slot.vehicle and slot.vehicle.v_number.lower() == vehicle_number.lower():
                    vehicle: Vehicle = slot.vehicle
                    slot.vehicle = None
                    print(colored(f"Vehicle with number '{vehicle.v_number}' removed from parking", "green"))
                    return
        else:
            raise ValueError("Vehicle not found.")

def show_layout():
        columns=session["cols"]
        rows=session["rows"]
        print("row: ",rows)
        col= session["cols1"]
        row = session["rows1"]
        col_info = [f'<{col}>' for col in range(1, columns + 1)]
        print(colored(f"|{''.join(col_info)}|columns", "yellow"))

        print_border(text="rows")

        for i, row in enumerate(slots, 1):
            string_to_printed = "|"
            for j, col in enumerate(row, 1):
                string_to_printed += colored(f"[{col.vehicle if col.vehicle else ' '}]",
                                             "red" if col.vehicle else "green")
            string_to_printed += colored(f"|<{i}>", "cyan")
            print(string_to_printed)

        print_border()

def print_border(text=""):
        columns = session["cols"]
        print(colored(f"|{'-' * columns * 3}|{colored(text, 'cyan')}", "blue"))

def get_slot_count():
        count = 0
        for row in slots:
            for slot in row:
                if slot.is_empty:
                    count += 1
        return count


def get_slots(rows, columns):
        slots = []
        for row in range(0, rows):
            col_slot = []
            for col in range(0, columns):
                col_slot.append(Slot())
            slots.append(col_slot)
        return slots


@app.route("/adminlogin", methods=["GET","POST"])
def admin_login():
    if request.method == "POST":
        uid=request.form["uid"]
        pwd=request.form["pwd"]

        if uid=="admin" and pwd=="admin":
            return render_template("adminhome.html")
        else:
            return render_template("adminlogin.html", msg="Your Login attempt was not successful. Please try again!!")
    return render_template("adminlogin.html")

@app.route("/user_reg", methods=["GET","POST"])
def user_reg():
    if request.method == "POST":
        print('hi')
        db = MySQLdb.connect("localhost", "root", "", "parking")
        c1 = db.cursor()
        uname = request.form["uname"]
        addr = request.form["addr"]
        city = request.form["city"]
        mno = request.form["mno"]
        emailid = request.form["emailid"]
        pwd = request.form["pwd"]
        c1.execute("Select emailid from user where emailid='%s'" %emailid)
        row=c1.fetchone()
        if (row is not None):
            return render_template("user_reg.html", msg="UserID Already Inserted!!!")
        else:
            c1.execute("INSERT INTO user VALUES ('%s','%s','%s','%s','%s','%s')" % (uname, addr, city,mno,emailid,pwd))
            db.commit()
            return render_template("user_reg.html", msg="User Details Submitted!!!")
    return render_template("user_reg.html")

@app.route("/userlogin", methods=["GET","POST"])
def userlogin():
    if request.method == "POST":
        db = MySQLdb.connect("localhost", "root", "", "parking")
        c1 = db.cursor()
        eid=request.form["eid"]
        pwd=request.form["pwd"]
        print(eid,pwd)
        c1.execute("select * from user where emailid='%s' and pwd='%s'"%(eid,pwd))
        if c1.rowcount>=1:
            row=c1.fetchone()
            session["eid"]=eid
            session["uname"]=row[0]

            return render_template("userhome.html")
        else:
            return render_template("userlogin.html", msg="Your Login attempt was not successful. Please try again!!")
    return render_template("userlogin.html")

@app.route("/adminhome")
def adminhome():
    return render_template('adminhome.html')

@app.route("/vehicle", methods=["GET","POST"])
def vehicle():
    if request.method == "POST":
        db = MySQLdb.connect("localhost", "root", "", "parking")
        c1 = db.cursor()
        vtype = request.form["vtype"]
        cost = int(request.form["cost"])
        rows = int(request.form["row"])
        cols = int(request.form["col"])
        uname=session["uname"]
        c1.execute("Select * from vehicle where vtype='%s'" %vtype)
        row=c1.fetchone()
        if (row is not None):
            return render_template("vehicle.html", msg="Vehicle Details Already Inserted!!!")
        else:
            c1.execute("INSERT INTO vehicle VALUES ('%s','%d','%d','%d')" % (vtype,rows,cols,cost))
            db.commit()
            return render_template("vehicle.html", msg="Vehicle Details Submitted!!!")
    return render_template("vehicle.html")


@app.route("/parking", methods=["GET","POST"])
def parking():
    if request.method == "POST":
        db = MySQLdb.connect("localhost", "root", "", "parking")
        c1 = db.cursor()
        vtype = request.form["vtype"]
        vnumber = request.form["vnumber"]
        rows = int(request.form["rows"])
        cols = int(request.form["cols"])
        h = int(request.form["h"])
        uname = session["uname"]
        c1.execute("Select cost,rows,cols from vehicle where vtype='%s'" % vtype)
        row = c1.fetchone()
        cost=row[0]
        r=row[1]
        c=row[2]
        payment=h*cost
        c1.execute("INSERT INTO parking VALUES ('%s','%s','%s','%d','%d','%d','%d','%s')" % (uname,vtype,vnumber,rows,cols,h,cost,'booked'))
        db.commit()
        park_vehicle(vtype,vnumber,r,c,rows,cols)
        return render_template("parking.html", msg="Parking Details Submitted!!!")
    return render_template("parking.html")

@app.route("/payment", methods=["GET","POST"])
def payment():

    uname = session["uname"]
    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()
    c1.execute("select uname,vtype,vnumber,hours,payment from parking where uname='%s' and status='booked'"%(uname))
    data = c1.fetchall()
    return render_template("payment.html", data=data)


@app.route("/payment1", methods=["GET", "POST"])
@app.route("/payment1/<string:uname>/<string:vtype>/<string:vnumber>/<int:hours>/<int:payment>", methods=["GET", "POST"])
def payment1(uname, vtype, vnumber,hours,payment):
    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()

    if request.method == "POST":
        if  request.form["b1"]=="SUBMIT":
            db = MySQLdb.connect("localhost", "root", "", "parking")
            c1 = db.cursor()
            uname = request.form["uname"]
            vtype = request.form["vtype"]
            vnumber = request.form["vnumber"]
            hours = int(request.form["hours"])
            payment = int(request.form["payment"])

            ptype = request.form["ptype"]
            cnumber = request.form["cnumber"]
            pdate= request.form["pdate"]


            c1.execute("INSERT INTO payment VALUES ('%s','%s','%s','%d','%d','%s','%s','%s')" % (uname, vtype,vnumber,hours, payment, ptype, cnumber, pdate))
            db.commit()
            c1.execute("update parking set status='%s' where uname='%s'  and status='booked'" % ('paid',uname))
            db.commit()

            return render_template("payment1.html", msg="Payment Details Submitted!!!")

    return render_template("payment1.html",uname=uname, vtype=vtype, vnumber=vnumber,hours=hours, payment=payment)

@app.route("/userviewpayment", methods=["GET","POST"])
def userviewpayment():

    uname = session["uname"]
    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()
    c1.execute("select * from payment where uname='%s' "%(uname))
    data = c1.fetchall()
    return render_template("userviewpayment.html", data=data)

@app.route("/adminviewpayment", methods=["GET","POST"])
def adminviewpayment():
    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()
    c1.execute("select * from payment")
    data = c1.fetchall()
    return render_template("adminviewpayment.html", data=data)




@app.route("/viewusers", methods=["GET","POST"])
def viewusers():

    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()
    c1.execute("select uname,addr,city,mno,emailid from user")
    data = c1.fetchall()
    return render_template("viewusers.html", data=data)

@app.route("/viewbooking", methods=["GET","POST"])
def viewbooking():
    db = MySQLdb.connect("localhost", "root", "", "parking")
    c1 = db.cursor()
    c1.execute("select uname,vtype,vnumber,rows,cols,hours,payment,status from parking")
    data = c1.fetchall()
    return render_template("viewbooking.html", data=data)

@app.route("/viewbooking1", methods=["GET","POST"])
def viewbooking1():
    if request.method == "POST":
        if (request.form["sub"] == "SUBMIT"):
            db = MySQLdb.connect("localhost", "root", "", "parking")
            c1 = db.cursor()
            vtype=request.form["vtype"]
            c1.execute("select rows,cols from vehicle where vtype='%s'" % (vtype))
            data = c1.fetchone()
            r=data[0]
            c=data[1]
            c1.execute("select rows,cols from parking where vtype='%s'" % (vtype))
            data1 = c1.fetchall()

            return render_template("viewbooking1.html",r=r ,c=c,r1=data1)
    return render_template("viewbooking1.html",r=0 ,c=0,r1='')

if __name__ == "__main__":
    app.run(debug=True)