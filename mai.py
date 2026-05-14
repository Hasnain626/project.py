import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from time import strftime
import random


# =========================================================
# Pakistan & International Flight Booking System
# =========================================================
class FlightBookingSystem:

    def __init__(self, root):

        self.root = root
        self.root.title(
            "Pakistan & International Flight Booking System"
        )

        self.root.geometry("1250x720")
        self.root.configure(bg="#dfe6e9")

        # =========================================================
        # FLIGHTS DATA
        # =========================================================
        self.flights = [

            # ================= NATIONAL =================
            {
                "flight_no": "PIA101",
                "airline": "PIA",
                "from": "Karachi",
                "to": "Lahore",
                "category": "National"
            },

            {
                "flight_no": "AB102",
                "airline": "AirBlue",
                "from": "Karachi",
                "to": "Islamabad",
                "category": "National"
            },

            {
                "flight_no": "SA103",
                "airline": "Serene Air",
                "from": "Lahore",
                "to": "Peshawar",
                "category": "National"
            },

            {
                "flight_no": "FJ104",
                "airline": "Fly Jinnah",
                "from": "Quetta",
                "to": "Karachi",
                "category": "National"
            },

            # ================= INTERNATIONAL =================
            {
                "flight_no": "EM201",
                "airline": "Emirates",
                "from": "Karachi",
                "to": "Dubai",
                "category": "International"
            },

            {
                "flight_no": "QA202",
                "airline": "Qatar Airways",
                "from": "Lahore",
                "to": "Doha",
                "category": "International"
            },

            {
                "flight_no": "ET203",
                "airline": "Etihad Airways",
                "from": "Islamabad",
                "to": "Abu Dhabi",
                "category": "International"
            },

            {
                "flight_no": "TK204",
                "airline": "Turkish Airlines",
                "from": "Karachi",
                "to": "Istanbul",
                "category": "International"
            }
        ]

        self.create_widgets()
        self.load_flights()
        self.show_time()

    # =========================================================
    # GUI DESIGN
    # =========================================================
    def create_widgets(self):

        # =========================================================
        # TITLE
        # =========================================================
        title = tk.Label(
            self.root,
            text="Pakistan & International Flight Booking System",
            font=("Arial", 24, "bold"),
            bg="#1e3799",
            fg="white",
            pady=15
        )

        title.pack(fill="x")

        # =========================================================
        # CLOCK
        # =========================================================
        self.clock_label = tk.Label(
            self.root,
            font=("Arial", 14, "bold"),
            bg="#dfe6e9",
            fg="black"
        )

        self.clock_label.pack(pady=5)

        # =========================================================
        # LEFT FRAME
        # =========================================================
        left_frame = tk.Frame(
            self.root,
            bg="white",
            bd=2,
            relief="solid"
        )

        left_frame.place(
            x=20,
            y=90,
            width=350,
            height=600
        )

        tk.Label(
            left_frame,
            text="Passenger Details",
            font=("Arial", 18, "bold"),
            bg="white"
        ).pack(pady=10)

        # =========================================================
        # NAME
        # =========================================================
        tk.Label(
            left_frame,
            text="Passenger Name",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=15)

        self.name_entry = tk.Entry(
            left_frame,
            font=("Arial", 12)
        )

        self.name_entry.pack(
            padx=15,
            pady=5,
            fill="x"
        )

        # =========================================================
        # CNIC / PASSPORT
        # =========================================================
        tk.Label(
            left_frame,
            text="CNIC / Passport",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=15)

        self.cnic_entry = tk.Entry(
            left_frame,
            font=("Arial", 12)
        )

        self.cnic_entry.pack(
            padx=15,
            pady=5,
            fill="x"
        )

        # =========================================================
        # PHONE
        # =========================================================
        tk.Label(
            left_frame,
            text="Phone Number",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=15)

        self.phone_entry = tk.Entry(
            left_frame,
            font=("Arial", 12)
        )

        self.phone_entry.pack(
            padx=15,
            pady=5,
            fill="x"
        )

        # =========================================================
        # SELECT FLIGHT
        # =========================================================
        tk.Label(
            left_frame,
            text="Select Flight",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=15)

        self.flight_combo = ttk.Combobox(
            left_frame,
            font=("Arial", 11),
            state="readonly"
        )

        self.flight_combo.pack(
            padx=15,
            pady=5,
            fill="x"
        )

        # =========================================================
        # SELECT CLASS
        # =========================================================
        tk.Label(
            left_frame,
            text="Select Ticket Class",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=15)

        self.class_combo = ttk.Combobox(
            left_frame,
            font=("Arial", 11),
            state="readonly",
            values=[

                "Economy Class - PKR 10000",
                "Executive Class - PKR 25000",
                "Special Class - PKR 50000"
            ]
        )

        self.class_combo.pack(
            padx=15,
            pady=5,
            fill="x"
        )

        # =========================================================
        # BOOK BUTTON
        # =========================================================
        tk.Button(
            left_frame,
            text="Book Flight",
            font=("Arial", 12, "bold"),
            bg="#00b894",
            fg="white",
            command=self.book_flight
        ).pack(
            pady=10,
            ipadx=10,
            ipady=5
        )

        # =========================================================
        # CANCEL BUTTON
        # =========================================================
        tk.Button(
            left_frame,
            text="Cancel Booking",
            font=("Arial", 11, "bold"),
            bg="#d63031",
            fg="white",
            command=self.cancel_booking
        ).pack(
            pady=8,
            ipadx=10,
            ipady=5
        )

        # =========================================================
        # CLEAR BUTTON
        # =========================================================
        tk.Button(
            left_frame,
            text="Clear Fields",
            font=("Arial", 11, "bold"),
            bg="#636e72",
            fg="white",
            command=self.clear_fields
        ).pack(
            pady=8,
            ipadx=10,
            ipady=5
        )

        # =========================================================
        # RIGHT FRAME
        # =========================================================
        right_frame = tk.Frame(
            self.root,
            bg="white",
            bd=2,
            relief="solid"
        )

        right_frame.place(
            x=390,
            y=90,
            width=830,
            height=600
        )

        tk.Label(
            right_frame,
            text="Flight Booking Record",
            font=("Arial", 18, "bold"),
            bg="white"
        ).pack(pady=10)

        # =========================================================
        # SEARCH BAR
        # =========================================================
        search_frame = tk.Frame(right_frame, bg="white")
        search_frame.pack(fill="x", padx=10)

        tk.Label(
            search_frame,
            text="Search Passenger:",
            bg="white",
            font=("Arial", 11)
        ).pack(side="left")

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 11)
        )

        self.search_entry.pack(side="left", padx=10)

        tk.Button(
            search_frame,
            text="Search",
            bg="#0984e3",
            fg="white",
            command=self.search_booking
        ).pack(side="left")

        # =========================================================
        # TABLE
        # =========================================================
        columns = (
            "Passenger",
            "Airline",
            "Flight No",
            "From",
            "To",
            "Type",
            "Class",
            "Price"
        )

        self.tree = ttk.Treeview(
            right_frame,
            columns=columns,
            show="headings",
            height=22
        )

        for col in columns:

            self.tree.heading(col, text=col)
            self.tree.column(col, width=95)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    # =========================================================
    # LIVE CLOCK
    # =========================================================
    def show_time(self):

        current_time = strftime('%H:%M:%S %p')

        self.clock_label.config(
            text=f"Current Time: {current_time}"
        )

        self.clock_label.after(1000, self.show_time)

    # =========================================================
    # LOAD FLIGHTS
    # =========================================================
    def load_flights(self):

        flight_list = []

        for flight in self.flights:

            item = (
                f"{flight['airline']} | "
                f"{flight['flight_no']} | "
                f"{flight['from']} -> {flight['to']} | "
                f"{flight['category']}"
            )

            flight_list.append(item)

        self.flight_combo["values"] = flight_list

    # =========================================================
    # BOOK FLIGHT
    # =========================================================
    def book_flight(self):

        name = self.name_entry.get()
        cnic = self.cnic_entry.get()
        phone = self.phone_entry.get()

        selected_flight = self.flight_combo.get()
        selected_class = self.class_combo.get()

        # =========================================================
        # VALIDATION
        # =========================================================
        if (
            name == "" or
            cnic == "" or
            phone == "" or
            selected_flight == "" or
            selected_class == ""
        ):

            messagebox.showerror(
                "Error",
                "Please fill all fields"
            )

            return

        # =========================================================
        # GET FLIGHT NUMBER
        # =========================================================
        flight_no = selected_flight.split(" | ")[1]

        selected_data = None

        for flight in self.flights:

            if flight["flight_no"] == flight_no:

                selected_data = flight
                break

        # =========================================================
        # CLASS PRICE
        # =========================================================
        class_name = selected_class.split(" - ")[0]

        if class_name == "Economy Class":
            price = 10000

        elif class_name == "Executive Class":
            price = 25000

        else:
            price = 50000

        # =========================================================
        # RANDOM SEAT + BOOKING ID
        # =========================================================
        seat_no = random.randint(1, 150)
        booking_id = random.randint(1000, 9999)

        # =========================================================
        # INSERT INTO TABLE
        # =========================================================
        self.tree.insert(
            "",
            tk.END,
            values=(

                name,
                selected_data["airline"],
                selected_data["flight_no"],
                selected_data["from"],
                selected_data["to"],
                selected_data["category"],
                class_name,
                f"PKR {price}"
            )
        )

        # =========================================================
        # DATE
        # =========================================================
        current_date = datetime.now().strftime("%d-%m-%Y")

        # =========================================================
        # NATIONAL TICKET
        # =========================================================
        if selected_data["category"] == "National":

            ticket = f"""
================================================
            NATIONAL FLIGHT TICKET
================================================

Booking ID      : FB{booking_id}
Date            : {current_date}

Passenger Name  : {name}
CNIC            : {cnic}
Phone Number    : {phone}

Airline         : {selected_data['airline']}
Flight Number   : {selected_data['flight_no']}

Departure From  : {selected_data['from']}
Destination     : {selected_data['to']}

Ticket Class    : {class_name}
Seat Number     : {seat_no}

Total Price     : PKR {price}

Flight Type     : National

================================================
               THANK YOU
================================================
"""

        # =========================================================
        # INTERNATIONAL TICKET
        # =========================================================
        else:

            ticket = f"""
================================================
         INTERNATIONAL FLIGHT TICKET
================================================

Booking ID      : FB{booking_id}
Date            : {current_date}

Passenger Name  : {name}
Passport/CNIC   : {cnic}
Phone Number    : {phone}

Airline         : {selected_data['airline']}
Flight Number   : {selected_data['flight_no']}

Departure From  : {selected_data['from']}
Destination     : {selected_data['to']}

Ticket Class    : {class_name}
Seat Number     : {seat_no}

Total Price     : PKR {price}

Flight Type     : International

================================================
             HAPPY JOURNEY
================================================
"""

        # =========================================================
        # SHOW TICKET
        # =========================================================
        messagebox.showinfo(
            "Flight Ticket",
            ticket
        )

        # =========================================================
        # SAVE TICKET
        # =========================================================
        self.save_ticket(ticket)

        self.clear_fields()

    # =========================================================
    # SAVE TICKET
    # =========================================================
    def save_ticket(self, ticket):

        file = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if file:

            with open(file, "w") as f:
                f.write(ticket)

            messagebox.showinfo(
                "Saved",
                "Ticket saved successfully"
            )

    # =========================================================
    # SEARCH BOOKING
    # =========================================================
    def search_booking(self):

        search_text = self.search_entry.get().lower()

        for item in self.tree.get_children():

            values = self.tree.item(item)["values"]

            if search_text in str(values).lower():

                self.tree.selection_set(item)
                self.tree.focus(item)

                return

        messagebox.showerror(
            "Not Found",
            "Booking not found"
        )

    # =========================================================
    # CANCEL BOOKING
    # =========================================================
    def cancel_booking(self):

        selected_item = self.tree.selection()

        if not selected_item:

            messagebox.showerror(
                "Error",
                "Please select booking"
            )

            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Cancel selected booking?"
        )

        if confirm:

            self.tree.delete(selected_item)

            messagebox.showinfo(
                "Cancelled",
                "Booking cancelled successfully"
            )

    # =========================================================
    # CLEAR FIELDS
    # =========================================================
    def clear_fields(self):

        self.name_entry.delete(0, tk.END)
        self.cnic_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

        self.flight_combo.set("")
        self.class_combo.set("")


# =========================================================
# MAIN PROGRAM
# =========================================================
if __name__ == "__main__":

    root = tk.Tk()

    app = FlightBookingSystem(root)

    root.mainloop() 
                                                     