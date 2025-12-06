from ticketsystem_manager import ticketsystem #makes common code accesible in the program
import sys


#Menu with options for user
def usermenu():
    print("\n Sport Ticket Reservation System")
    print("1. Book a ticket")
    print("2. Cancel a ticket")
    print("3. Update a ticket")
    print("4. View ticket report")
    print("5. Exit")

def main():
    tickets = ticketsystem() #instantiates ticketsystem class from ticketsystem_manager
    while True: #mainloop to  keep program running until user exits
        usermenu()
        choice = input("Enter your choice (1-5): ").strip() #allows user input and removes any spaces
        
        if choice == '1':
            ticketdetails = tickets.bookticket() #calls bookticket from ticketsystem_manager
            print("Your ticket has been booked successfully")
            print(ticketdetails)
            
        elif choice == '2':
            ticketID = input("Enter your ticket number to cancel: ").strip()
            if tickets.cancelticket(ticketID): #calls cancelticket from ticketsystem_manager and informs user of cancellation result
                print("Your ticket has been cancelled successfully!")
            else:
                print("Ticket not found. Please check your ticket number and try again.")
                
        elif choice == '3':
            ticketnumber = input("Enter your ticket number to update: ").strip()
            
            if tickets.findticket(ticketnumber) is None: #checks if number exists, if not found informs user
                print("Ticket not found. Please check your ticket number.")
                continue
            
            newsection = input("Enter your new section A, B, C, or D: ").strip().upper() #allows user input and removes any spaces
            newseat = input("Enter your new seat number between 1 and 500: ").strip() #allows user input and removes any spaces
            
            try:
                newseat = int(newseat)
            except ValueError:
                print("Invalid seat number. It must be an integer.")
                continue
            
            try:
                result = tickets.updateticket(ticketnumber, newsection, newseat) #makes changes if details are correct and informs user of result
            except ValueError as error:
                print(error)
                continue
                
            if result:
                print("Your ticket has been updated successfully!")
                print(result)
            else:
                print("Ticket not found. Please check your ticket number, section and seat number.")
            

        elif choice == '4':
             reportlines = tickets.viewreport() #fetches all ticket details from ticketsystem_manager
             if reportlines:
                 for line in reportlines: #iterates through report and prints each tickets info. If no tickets informs users
                     print(line)
             else:
                 print("No tickets have been booked yet.")
            
        elif choice == '5':
            print("Exiting, Goodbye...")
            tickets.csv_save_tickets()  # Ensures all tickets are saved before exiting
            sys.exit()  # Properly exits the program after goodbye message
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
    
    
