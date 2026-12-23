from tkinter import *
from PIL import ImageTk, Image
import re
import os

# Always look for the images and Foodlist.txt next to this file
os.chdir(os.path.dirname(os.path.abspath(__file__)))

global foodlist
foodlist = []

# Create the main window
root = Tk()
root.title("Cookly")
root.geometry("850x600")
icon_image = PhotoImage(file="icon.png")
root.iconphoto(True, icon_image)
root.configure(bg="burlywood2")

# Function to safely enable back the buttons after closing a window
def safe_enable(button):
    try:
        button.config(state=NORMAL)
    except TclError:
        pass  # Ignore errors if button is already destroyed or not found

# First button function - Discover recipes
def Discover():
    # Create a new popup window for recipe discovery
    screen1 = Toplevel()
    screen1.title("Cookly")
    screen1.geometry("400x600")
    screen1.configure(bg="burlywood2")

    # Disable main button while this window is open
    page1.config(state=DISABLED)
    # Re-enable button when this window is closed
    screen1.bind("<Destroy>", lambda event: safe_enable(page1))

    # Instruction label at top of window
    label = Label(screen1, text="Double-click a recipe to see its ingredients", bg="burlywood2", fg="oldlace", font=("Helvetica", 14))
    label.pack(pady=(15, 0))

    # Scrollbar and listbox setup for recipes list (scrollbar written with some help from AI)
    scroll = Scrollbar(screen1)
    scroll.pack(side=RIGHT, fill=Y)

    options = Listbox(screen1, selectmode="single", width=30, height=18, yscrollcommand=scroll.set, font=("Helvetica", 14))
    options.pack(padx=10, pady=10, expand=YES)
    
    x = ""      # Variable to store full file content as a string
    names = ["Pizza Napoletana", "Tonkotsu Ramen", "Shawarma", "Korean Fried Chicken", "Tagliatelle",
                 "Tiramisu", "Brisket", "Sushi", "Pasta", "Spaghetti", "Butter Chicken", "Steak", "Soup",
                 "Tacos", "Paella", "Burrito", "Fish and Chips", "Poutine", "Tajine", "Sesame Chicken and Rice",
                 "Sweet Potato Fries", "Chicken Tenders", "Caesar Salad", "Macaroni and Cheese", "Mozzarella Sticks",
                 "French Fries", "Crepes", "Pho", "Croissant", "Falafel", "Apple Pie"]
    
    try:
        f = open("Foodlist.txt", "r")
        x = f.read()
        f.close()
        
        lines = x.splitlines()
        names = []
        for line in lines:
            if ":" in line:
                name = line.split(":")[0].strip()
                names.append(name)
    except:
        pass
        
    s = x  # Save the entire file content for regex searching

    # Clear listbox to avoid duplicates if reopened
    options.delete(0, END)

    # Add recipe names to the listbox with colors
    for i in range(len(names)):
        options.insert(END, names[i])
        options.itemconfig(i, bg="oldlace", fg="burlywood2")

    # Function triggered on selecting a recipe
    def selected(event):
        # Do nothing if no recipe is selected
        if not options.curselection():
            return

        # New window for showing ingredients
        ingre = Toplevel()
        ingre.title("Cookly")
        ingre.geometry("400x400")
        ingre.configure(bg="burlywood2")

        chosen = options.get(options.curselection())  # Get selected recipe name
        lfood = Label(ingre, text=chosen, bg="burlywood2", fg="oldlace", font=("Helvetica", 25))
        lfood.pack()

        # Use regex to find ingredients list for the chosen recipe
        pattern = r"^\s*" + re.escape(chosen) + r"\s*:\s*(.*)"
        match = re.search(pattern, s, re.MULTILINE)
        if match:
            food = match.group(1)
            # Split on commas, but not the ones inside brackets
            ingredients = re.split(r",\s*(?![^()]*\))", food)
            idk = "Ingredients:\n"
            for i in range(len(ingredients)):
                idk += ingredients[i] + "\n"

            label3 = Label(ingre, text=idk, bg="burlywood2", fg="oldlace", font=("Helvetica", 20))
            label3.pack()

    screen1.bind('<Return>', selected)  # Bind Enter key to selecting a recipe
    options.bind('<Double-Button-1>', selected)  # Double-click works too
    scroll.config(command=options.yview)  # Connect scrollbar to listbox scroll
    screen1.mainloop()

# Second button function - Use my ingredients to find recipes
def Use():
    # Create window for entering ingredients
    screen2 = Toplevel()
    screen2.title("Cookly")
    screen2.geometry("400x500")
    screen2.configure(bg="burlywood2")

    # Disable main button while window open and re-enable on close
    page2.config(state=DISABLED)
    screen2.bind("<Destroy>", lambda event: safe_enable(page2))

    # Prompt user to enter ingredients
    label2 = Label(screen2, text="Enter your ingredients:", bg="burlywood2", fg="oldlace", font=("Helvetica", 25))
    label2.place(x=30, y=25)

    food_labels = []  # To hold labels confirming added ingredients

    # Function to handle ingredient submission
    def Submit():
        nonlocal food_labels
        global foodlist

        # Get input, strip whitespace, and check length > 1 for validity
        foo = entry.get().strip()
        if len(foo) > 1:
            food = foo.lower()
            if food not in foodlist:  # Don't count the same ingredient twice
                foodlist.append(food)  # Add to global ingredient list

            # Show confirmation message
            food_label.config(text="Added " + str(len(foodlist)) + " ingredient(s).")
            food_label.place(x=30, y=120)

            # Remove any old error or status labels
            label6.place_forget()
            label5.place_forget()

            entry.delete(0, 'end')  # Clear entry box for next ingredient

    # Function to handle final submission and find matching recipes
    def Done():
        global foodlist

        # Clear old ingredient added labels
        food_label.place_forget()
        food_labels.clear()
        label6.place_forget()
        label5.place_forget()

        counts = {}  # Dictionary to count matching ingredients per recipe

        # Show error if no ingredients entered
        if len(foodlist) == 0:
            label5.config(text="Please enter ingredients first.")
            label5.place(x=35, y=120)
            return

        # Try to read recipe file for matching
        try:
            f = open("Foodlist.txt", "r")
            lines = f.readlines()
            f.close()
        except FileNotFoundError:
            # File not found or error
            label5.config(text="ERROR: Please make sure Foodlist.txt is installed.")
            label5.place(x=70, y=120)
            foodlist.clear()
            return

        # Loop through each entered ingredient and find matching recipes
        for user in foodlist:
            for line in lines:
                if ":" in line:
                    parts = line.strip().split(":")
                    name = parts[0].strip()
                    text = parts[1].lower()
                    if user in text:
                        if name in counts:
                            counts[name] += 1
                        else:
                            counts[name] = 1

        # No matches found
        if len(counts) == 0:
            label5.config(text="No matching recipes found.")
            label5.place(x=45, y=120)
        else:
            # Find highest match count
            bestcount = -1
            bestlist = []

            for name, count in counts.items():
                if count > bestcount:
                    bestcount = count

            # Collect all recipes with highest match count
            for name, count in counts.items():
                if count == bestcount:
                    bestlist.append(name)

            label6.config(text="")
            label5.config(text="")
            total = len(foodlist)

            # Display results: single best or multiple top matches
            if len(bestlist) == 1:
                best = bestlist[0]
                text = "Best Match (" + str(bestcount) + "/" + str(total) + " ingredients):\n" + best
            else:
                text = "Top Matches (" + str(bestcount) + "/" + str(total) + " ingredients):"
                for i in range(len(bestlist)):
                    text += "\n" + "-" + bestlist[i]

            label6.config(text=text, justify=LEFT)
            label6.place(x=30, y=120)

        foodlist.clear()  # Clear ingredients list for next use

    # Setup UI components for ingredient input and buttons
    label6 = Label(screen2, text="", bg="burlywood2", fg="oldlace", font=("Helvetica", 18))
    label5 = Label(screen2, text="", bg="burlywood2", fg="oldlace", font=("Helvetica", 18))
    food_label = Label(screen2, text="", bg="burlywood2", fg="oldlace", font=("Helvetica", 14))

    entry = Entry(screen2)
    entry.place(x=30, y=80, height=25, width=240)

    enter = Button(screen2, text="Done", bg="White", command=lambda: Done())
    enter.place(x=316, y=80, height=25)

    submit = Button(screen2, text="Submit", bg="White", command=lambda: Submit())
    screen2.bind("<Return>", lambda event: Submit())
    submit.place(x=270, y=80, height=25)

# Third button function - Make your own recipe
def Make():
    # New window for submitting new recipes
    screen3 = Toplevel()
    screen3.title("Cookly")
    screen3.geometry("400x300")
    screen3.configure(bg="burlywood2")

    # Disable main button while window open and re-enable on close
    page3.config(state=DISABLED)
    screen3.bind("<Destroy>", lambda event: safe_enable(page3))

    # Save new recipe to file
    def save():
        name = nameentry.get().strip()
        ing = ingentry.get().strip()

        # Both fields must be filled
        if name and ing:
            new = "\n" + name + ": " + ing
            saved = False
            try:
                f = open("Foodlist.txt", "a")
                f.write(new)
                f.close()
                saved = True
            except IOError:
                status.config(text="Error: Could not save to Foodlist.txt", fg="red")
                saved = False

            # Show success or error message
            if saved:
                status.config(text=name + " saved successfully!", fg="green")
                nameentry.delete(0, END)
                ingentry.delete(0, END)
                
        else:
            status.config(text="Please fill in both fields.", fg="red")

    # Setup UI for entering new recipe details
    title = Label(screen3, text="Submit a New Recipe", bg="burlywood2", fg="oldlace", font=("Helvetica", 20, "bold"))
    title.pack(pady=(20, 10))

    namel = Label(screen3, text="Recipe Name:", bg="burlywood2", fg="oldlace", font=("Helvetica", 12))
    namel.pack(pady=(5, 0))

    nameentry = Entry(screen3, width=30, bg="oldlace", fg="burlywood2")
    nameentry.pack(pady=(0, 10))

    inglbl = Label(screen3, text="Ingredients (comma-separated):", bg="burlywood2", fg="oldlace", font=("Helvetica", 12))
    inglbl.pack(pady=(5, 0))

    ingentry = Entry(screen3, width=40, bg="oldlace", fg="burlywood2")
    ingentry.pack(pady=(0, 10))

    savebtn = Button(screen3, text="Submit Recipe", command=lambda: save(), bg="White", fg="burlywood2", font=("Helvetica", 14, "bold"), width=20)
    savebtn.pack(pady=10)

    status = Label(screen3, text="", bg="burlywood2", font=("Helvetica", 12))
    status.pack()

    screen3.mainloop()

# Setup main window buttons for navigation
page1 = Button(root, text="Discover our recipes", width=30, height=6, bg="White", command=lambda: Discover())
page2 = Button(root, text="Use my ingredients", width=30, height=6, bg="White", command=lambda: Use())
page3 = Button(root, text="Make your own", width=30, height=6, bg="White", command=lambda: Make())

page1.place(relx=0.1, rely=0.84)
page2.place(relx=0.355, rely=0.84)
page3.place(relx=0.61, rely=0.84)

# Load and resize images for the main screen
image = "bowls.jpg"
orig = Image.open(image)
resize = orig.resize((216, 500), Image.LANCZOS)
final = ImageTk.PhotoImage(resize)
fim = Label(root, image=final)
fim.place(relx=0.1)

image1 = "board.jpg"
orig1 = Image.open(image1)
resize1 = orig1.resize((216, 500), Image.LANCZOS)
final1 = ImageTk.PhotoImage(resize1)
fim1 = Label(root, image=final1)
fim1.place(relx=0.355)

image2 = "curry.jpg"
orig2 = Image.open(image2)
resize2 = orig2.resize((216, 500), Image.LANCZOS)
final2 = ImageTk.PhotoImage(resize2)
fim2 = Label(root, image=final2)
fim2.place(relx=0.61)

root.mainloop()
