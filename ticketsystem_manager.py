import random
import csv
import os

class ticketsystem:
    def __init__(self, CSV_FILE=None):
        if CSV_FILE is None: #checks if there is a path for the csv file if not a default path is generated
            CSV_FILE = os.path.join(os.getcwd(), "tickets.csv") #os module is used to combine current working directory to create file path
        self.CSV_FILE = CSV_FILE #file name is stored as an instance variable so it can be reused by other methods in the class
        self.tickets = self.csv_load_tickets() #Loads existing tickets into memory when the program is initialised
    def csv_load_tickets(self):
        try:
            with open(self.CSV_FILE, mode="r") as file: #opens csv file in read mode
                reader = csv.reader(file)
                next(reader)  # Skips header row of the file
                return [row for row in reader] #rows stored as lists in self.tickets
        except FileNotFoundError: 
            return [] #if file doesn't exist an empty list is initialised

    def csv_save_tickets(self):
        sortedtickets = sorted(self.tickets, key=lambda t: (t[2].upper(), int(t[3]))) #sorted by sections name and seat number as an integer
        with open(self.CSV_FILE, mode="w", newline="") as file: #opens file in write mode and overwrites ticket data
            writer = csv.writer(file)
            writer.writerow(["CustomerID", "Ticket Number", "Section", "Seat Number"]) #writes column headers to the csv file
            writer.writerows(sortedtickets) #writes all rows in the sortedtickets list to the csv file.

    def generate_cust_id(self):
        return f"{random.randint(10, 99)}" #returns random custID as a string
    
    def generate_ticket_num(self, cust_id):
        return f"{cust_id}-{random.randint(10000000, 99999999)}" #Combines the cust_id with random numbers to create the ticket number
    
    def allocate_seat(self):
        validsections = ['A', 'B', 'C', 'D']
        capacity = 500
        takenseats = {sec: set() for sec in validsections} #a dictionary is created, keys= section names, values= booked seat numbers 
        
        for ticket in self.tickets: #loops through the list of all tickets stored in self.tickets
            sec = ticket[2].upper() #section from the ticket is capitalised
            try:
                seat = int(ticket[3]) #attempts to convert seat number to integer
            except ValueError:
                continue
            if sec in takenseats:
                takenseats[sec].add(seat) #adds seat number to the correct section in the dictionary
    
        availablesections = []
        for sec in validsections:
            if len(takenseats[sec]) < capacity: #Compares number of booked seats in each section with the max capacity
                availablesections.append(sec) #adds sections with available seats to availablesections
    
        if not availablesections: #if no sections have available seats it's indicated that the stadium is full
            return None, None

        #Randomly selects an available section and seat number
        chosensection = random.choice(availablesections)
   
        allseats = set(range(1, capacity + 1)) #creates a set containing all seat numbers for the section
        availableseats = list(allseats - takenseats[chosensection]) #subtraction to compute the remaining available seats
    
        chosenseat = random.choice(availableseats) #converts the result into a list for random selection
    
        return chosensection, chosenseat #returned as a tuple

    def bookticket(self):
        cust_id = self.generate_cust_id()
        ticket_num = self.generate_ticket_num(cust_id)
        section, seat_num = self.allocate_seat()
        
        if section is None or seat_num is None: #if stadium is fully booked user is informed
            return "The stadium is full. No seats available."
    
        new_ticket = [cust_id, ticket_num, section, seat_num]
        
        self.tickets.append(new_ticket)
        self.csv_save_tickets() #adds ticket to the list and writes new ticket to csv
    
        users_ticket = f"Your Customer ID is {cust_id}, your Ticket Number is {ticket_num}, " \
                       f"your Section is {section}, and your Seat Number is {seat_num}"

        return users_ticket # Returns string for user in the GUI and terminal


    def cancelticket(self, ticketID):
        ticketID = ticketID.strip()
        for ticket in self.tickets: #Finds the ticket number and removes it from self.tickets
            if ticket[1] == ticketID:
                self.tickets.remove(ticket) 
                self.csv_save_tickets() #Updates the CSV file
                return True
        return False

    def findticket(self, ticketID):
        for ticket in self.tickets:
            if ticket[1].strip() == ticketID.strip(): #Searches for a ticket number and returns the ticket if found
                return ticket 
        return None

    def updateticket(self, ticketID, newsection, newseat):
        validsections = ['A', 'B', 'C', 'D']
        if newsection.upper() not in validsections:
            raise ValueError("Invalid section. Please enter A, B, C, or D.")
        
        if not (1 <= newseat <= 500): #ensures newseat is an integer between 1 and 500 if it isn't user is informed
            raise ValueError("Invalid seat number. Please enter a number between 1 and 500.")
            
        for ticket in self.tickets: #Updates the ticket's section and seat if found, then saves the changes
            if ticket[1].strip() == ticketID.strip():
                ticket[2] = newsection
                ticket[3] = newseat
                self.csv_save_tickets()
                return (f"Customer ID: {ticket[0]}, Ticket Number: {ticket[1]}, New Section: {ticket[2]}, New Seat: {ticket[3]}")
        return None #Informs user of the result


    def viewreport(self):
        if not self.tickets:
            return

        sortedtickets = sorted(self.tickets, key=lambda t: (t[2].upper(), int(t[3]))) #orders tickets by section and seat number

        reportlines = []
        header = f"{'Customer ID':<12}{'Ticket Number':<20}{'Section':<10}{'Seat'}" #strings are aligned to the left and width of characters is specified
        reportlines.append(header) #adds header to list
        reportlines.append("=" * 45) #creates a divider line using equal signs to make it easier to read
        
        for ticket in sortedtickets: #the loop formats each ticket's details into aligned columns and appends them to reportlines
            line = f"{ticket[0]:<12}{ticket[1]:<20}{ticket[2]:<10}{ticket[3]}" 
            reportlines.append(line)

        reportlines.append("=" * 45)
        return reportlines #creates a divider line to clearly show the end of the report
