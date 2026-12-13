import tkinter as tk

root = tk.Tk()
root.title("Greeting")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)

def say_hello():
    greeting_lable.config(text="Hello, world!")

greeting_lable = tk.Label(root, text="nothing to see here yet")
greeting_lable.grid(row=0, column=0)

hello_button = tk.Button(root, text="Click me", command=say_hello)
hello_button.grid(row=1, column=0)

root.mainloop()
