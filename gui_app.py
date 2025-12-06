
from ticketsystem_manager import ticketsystem #makes common code accesible in the program
import tkinter as tk
from tkinter import messagebox, simpledialog

class ticketsGUI:
    def __init__(self, window):
        self.window = window
        window.title("Sport Ticket Reservation System") #sets title of the main app window
        window.config(background="#fc8888") #hex code is used to set bg coulour of main window


        self.tickets = ticketsystem() # Initialise the ticket system from reservation_manager
       
    
    #creates a widget within the window with text and when clicked function is executed also adds 10 pixels of above and below widget
        self.bookbutton = tk.Button(window, text="Book a Ticket", command=self.bookticket) 
        self.bookbutton.pack(pady=10)
        self.bookbutton.config(font=('Ink Free',25,'bold'))

        self.updatebutton = tk.Button(window, text="Update a Ticket", command=self.updateticket)
        self.updatebutton.pack(pady=10)
        self.updatebutton.config(font=('Ink Free',25,'bold'))

        self.cancelbutton = tk.Button(window, text="Cancel a Ticket", command=self.cancelticket)
        self.cancelbutton.pack(pady=10)
        self.cancelbutton.config(font=('Ink Free',25,'bold'))

        self.reportbutton = tk.Button(window, text="View Ticket Report", command=self.viewreport)
        self.reportbutton.pack(pady=10)
        self.reportbutton.config(font=('Ink Free',25,'bold'))

        self.exitbutton = tk.Button(window, text="Exit", command=self.window.quit)
        self.exitbutton.pack(pady=10)
        self.exitbutton.config(font=('Ink Free',25,'bold'), fg='#fa4d4d')
        
     #text widget allows multiline text so a report of all booked tickets can be displayed within window
        self.reportdisplay = tk.Text(window, height=15, width=50) #15 rows of text and 50 characters per line
        self.reportdisplay.pack(pady=15) #15 pixels of space above and below widget


     #when the function is triggered it calls book_ticket from common code file, books ticket if available and updates the user with the result
    def bookticket(self):
         newticket = self.tickets.bookticket()
         if newticket:
             messagebox.showinfo("Success", f"Your ticket has been booked successfully!\n{newticket}")
         else:
             messagebox.showerror("Error", "Booking failed. The stadium might be full.")
             
      #this function asks user for ticket number and takes the users desired section. It then calls update_ticket from common code file, and updates the user
    def updateticket(self):
         ticketID = simpledialog.askstring("Update Ticket", "Enter your Ticket Number to update:") #opens a dialog asking user for desired section
         if not ticketID:
             return
             
         if self.tickets.findticket(ticketID) is None:
             messagebox.showerror("Error", "Ticket not found. Please check your ticket number.")
             return
             
         newsection = simpledialog.askstring("Update Ticket", "Enter your new section: A, B, C, or D") #must have 2 arguments
         if not newsection:
             return
                 
         newseat = simpledialog.askstring("Update Ticket", "Enter your new seat number between 1 and 500:")
         if not newseat:
             return
                 
         try: #converts newseat to an integer; if conversion fails, displays an error message and exits the function
             newseat = int(newseat)
         except ValueError:
             messagebox.showerror("Error", "Invalid seat number. It must be an integer.")
             return
         try: #calls updateticket with new ticket details to update the ticket details.
             updatedticket = self.tickets.updateticket(ticketID, newsection.upper(),newseat)
         except ValueError as error:
             messagebox.showerror("Error", str(error))
             return
                     
         if updatedticket:
             messagebox.showinfo("Success", f"Your ticket has been updated successfully!\n{updatedticket}")
         else:
             messagebox.showerror("Error", "Ticket update has failed. Check your ticket number and section availability.")
     
      #this function asks user for ticket number, it then calls cancel_ticket from common code file, and updates the user on whether cancellation was successful or not
    def cancelticket(self):
        ticketID = simpledialog.askstring("Cancel Ticket", "Enter your ticket number to cancel:") #opens adialog asking for desired section
        if ticketID:
            if self.tickets.cancelticket(ticketID):
                messagebox.showinfo("Success", "Your ticket has been cancelled succesfully!")
            else:
                messagebox.showerror("Error", "Cancellation failed. Ticket number not found.")
     
      #this function display current ticket report within a widget
    def viewreport(self):
        self.reportdisplay.config(state=tk.NORMAL)
        self.reportdisplay.delete("1.0", tk.END) #ensures previous data is cleared by deleting from the first character to the end
        reportlist = self.tickets.viewreport() #calls 'viewreport' in common code file to return full ticket details and if no tickets returns empty []
        
        if reportlist:
            reportstring = "Here Is The Current Ticket Report:\n" + "\n".join(reportlist)
            self.reportdisplay.insert(tk.END, reportstring) #adds details to the widget
        else:
            self.reportdisplay.insert(tk.END, "No tickets have been booked yet.") #if reportlist is empty user is informed
        self.reportdisplay.config(state=tk.DISABLED)
        

if __name__ == "__main__": #ensures certain parts of the code is executed only when script is run directly 
    window = tk.Tk() #creates the main GUI window
    appGUI = ticketsGUI(window)
    window.mainloop() #keeps the GUI window running and responsive
        
        
        
        
    


    
        
    
