import tkinter as tk
from tkinter import *
from tkinter import Canvas
import pandas as pd
import datetime
from PIL import Image, ImageTk  # Importing PIL for handling images

# Reading the Excel file
df = pd.read_excel('flight_data.xlsx')

# Turning 'Departure Time' column to datetime
df['Departure Time'] = pd.to_datetime(df['Departure Time'])

# Variables for showing data
start_index = 0
num_rows = 5  # number of rows showed

# Label for showing time
time_label = None

def update_time():
    global time_label
    current_time = datetime.datetime.now()
    time_label.config(text=current_time.strftime('%Y-%m-%d %H:%M:%S'))
    time_label.after(1000, update_time)

def get_text_box_color(row):
    departure_time = row['Departure Time']
    current_time = datetime.datetime.now()
    time_diff = departure_time - current_time
    if time_diff.total_seconds() < 0:  # Flight missed
        return 'red'
    elif time_diff.total_seconds() <= 3600:  # Less than 1 hour left
        return 'yellow'
    else:
        return 'white'

def display_row(row_index):
    global start_index

    if start_index >= len(df):
        start_index = 0
    row = df.iloc[start_index]
    row_data = [str(item) for item in row]
    row_text = '\t'.join(row_data)
    text_boxes[row_index].delete('1.0', tk.END)
    text_boxes[row_index].insert(tk.END, row_text)
    text_boxes[row_index].tag_configure('highlight', background=get_text_box_color(row))
    text_boxes[row_index].tag_add('highlight', '1.0', 'end')
    start_index += 1

    if row_index < num_rows - 1:
        root.after(1000, display_row, row_index + 1)
    else:
        root.after(5000, display_data)

def display_data():
    for textbox in text_boxes:
        textbox.delete('1.0', tk.END)

    display_row(0)

# Main window
root = tk.Tk()
root.title("Flight Data")
root.geometry("800x600")  # Set the window size
root.configure(bg='#000')

# Load the background image using PIL
image = Image.open("airport_bg.jpg")  # Load the image
image = image.resize((800, 600), Image.BICUBIC)  # Resize the image to fit the window
bg_image = ImageTk.PhotoImage(image)

# Create the Canvas widget
canvas: Canvas = tk.Canvas(root, width=800, height=600)
canvas.pack(fill="both", expand=True)

# Add the background image
canvas.create_image(0, 0, image=bg_image, anchor="nw")

# Creating label for showing time
time_label = Label(canvas, font=('Arial', 16), fg='white', bg='#000')
time_label_window = canvas.create_window(400, 30, window=time_label)

update_time()

# Creating Settings Button
settings_button = tk.Button(canvas, text='⚙️', font=('Arial', 16), bg='#333', fg='white')
settings_button_window = canvas.create_window(30, 30, window=settings_button)

text_boxes = []
for i in range(num_rows):
    text_box = tk.Text(canvas, width=120, height=1, font=('DS-Digital', '15'))
    text_box_window = canvas.create_window(400, 100 + i*40, window=text_box)
    text_boxes.append(text_box)

display_data()
root.mainloop()
