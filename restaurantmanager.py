import tkinter as t
from tkinter import ttk, messagebox

class restaurantorder:
    def __init__(self, win):
        self.win = win
        self.win.title("Restaurant Management Sys")

        self.menitems = {"Fries (side)":2,"Lunch":4,"Burger +fries": 5,"Pizza":5.50,"Cheeseburger+fries":5, "Drinks":1.50}

        self.exchange_rate = 82
        self.setupbg(win)
        frame = ttk.Frame(win)
        frame.place(relx = 0.5, rely = 0.5, anchor = t.CENTER)
        ttk.Label(frame,text = "Restaurant Order Manager", font = ("Arial", 20, "bold")).grid(row = 0, columnspan = 3, padx = 10, pady = 10)
        self.menulabel = {}
        self.menuquantity = {}

        for i, (item,price) in enumerate(self.menitems.items(), start = 1):
            label = ttk.Label(frame, text = f"{item}(£{price}): ",font = ("Arial", 12))
            label.grid(row = i, padx = 10, pady = 5)
            self.menulabel[item] = label
            quantityentry = ttk.Entry(frame, width = 5)
            quantityentry.grid(row = i, column = 1, padx = 10, pady = 5)
            self.menuquantity[item] = quantityentry

        self.currencyvar = t.StringVar()
        ttk.Label(frame, text = "Currency:",font = ("Arial", 12)).grid(row = len(self.menitems)+1, column = 0, padx = 10, pady = 5)
        currencydrop = ttk.Combobox(frame, textvariable = self.currencyvar, state = "readonly",width = 18, values = ("GBP","INR"))
        currencydrop.grid(row = len(self.menitems)+1, column = 1, padx = 10, pady = 5)
        currencydrop.current(0)
        self.currencyvar.trace("w", self.update_menu_prices)
        orderbtn = ttk.Button(frame, command = self.placeorder,text = "Place order")
        orderbtn.grid(row = len(self.menitems)+2, columnspan = 3, padx = 10, pady = 10)

    def setupbg(self, win):
        bgwidth,bgheight = 800,600
        canvas = t.Canvas(win, width = bgwidth, height = bgheight)
        canvas.pack()
        ogimage = t.PhotoImage(file = "food.png")
        bgimage = ogimage.subsample(ogimage.width()//bgwidth, ogimage.height()//bgheight)
        canvas.create_image(0,0, anchor = t.NW, image = bgimage)
        canvas.image = bgimage
    
    def update_menu_prices(self, *args):
        currency = self.currencyvar.get()
        symbol = "Rs" if currency == "INR" else "£"
        rate = self.exchange if currency == "INR" else 1
        for item, label in self.menulabel.items():
            price = self.menitems[item]*rate
            label.config(text = f"{item}({symbol}{price})")

    def placeorder(self):
        totalcost = 0
        ordersum = "Order Summary:\n"
        currency = self.currencyvar.get()
        symbol = "Rs" if currency == "INR" else "£"
        rate = self.exchange if currency == "INR" else 1
        
        for item,entry in self.menuquantity.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                price = self.menitems[item]*rate
                cost = quantity * price
                totalcost += cost
                if quantity > 0:
                    ordersum += f"{item}: {quantity}*{symbol}{price} = {symbol}{cost}\n"
        
        if totalcost > 0:
            ordersum += f"Total cost:{symbol}{totalcost}"
            messagebox.showinfo("Order Placed",ordersum)
        else:
            messagebox.showerror("Error","Please order at leat 1 item")

if __name__ == "__main__":
    win = t.Tk()
    app = restaurantorder(win)
    win.geometry("800x600")
    win.mainloop()