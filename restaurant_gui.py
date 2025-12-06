from tkinter import *

root = Tk()
root.title("Restaurant Menu")
root.geometry("500x600")

title_label = Label(root, text="WELCOME TO MY RESTAURANT", fg="white", bg="red", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

btn_order = Button(root, text="Make Order", fg="white", bg="green", width=20, height=2)
btn_order.pack(pady=5)

btn_menu = Button(root, text="Show Menu", fg="white", bg="blue", width=20, height=2)
btn_menu.pack(pady=5)

label_name = Label(root, text="Customer Name:", font=("Arial", 12))
label_name.pack()

entry_name = Entry(root, width=30)
entry_name.pack(pady=5)

label_notes = Label(root, text="Order Notes:", font=("Arial", 12))
label_notes.pack()

notes_box = Text(root, width=40, height=5)
notes_box.pack(pady=5)

label_meal = Label(root, text="Choose Meal Type:", font=("Arial", 12))
label_meal.pack()

meal_type = StringVar()

meal1 = Radiobutton(root, text="Chicken Meal", variable=meal_type, value="Chicken")
meal1.pack()

meal2 = Radiobutton(root, text="Beef Meal", variable=meal_type, value="Beef")
meal2.pack()

meal3 = Radiobutton(root, text="Vegetarian Meal", variable=meal_type, value="Vegetarian")
meal3.pack()

extra_cheese = IntVar()
check = Checkbutton(root, text="Add Extra Cheese", variable=extra_cheese)
check.pack(pady=10)

btn_submit = Button(root, text="Submit Order", bg="orange", fg="black", width=20, height=2)
btn_submit.pack(pady=20)

root.mainloop()
