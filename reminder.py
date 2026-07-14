import datetime as dt
import time
import tkinter as tk
import tkinter.font as tkFont
from tkinter.filedialog import askopenfilename
import ctypes

width = 1920
height = 1080

normal_size = 35
large_size = 155

time_to_break = 3600

btn_color = "orange"

only_days = "On"

selected_date = dt.date(2026,6,1)
today_date = dt.date.today()

def change_data(file):
    global selected_date, time_to_break, width, height, btn_color, only_days
    for line in file.readlines():
        if "selected_date" in line:
            a = int(line[line.find("=")+1:line.find("/")])
            b = int(line[line.find("/")+1:line.rfind("/")])
            c = int(line[line.rfind("/")+1:line.find(";")])
            selected_date = dt.date(a,b,c)
        elif "time_to_break" in line:
            time_to_break = int(line[line.find("=")+1:line.find(";")])
        elif "width" in line:
            width = int(line[line.find("=")+1:line.find(";")])
        elif "height" in line:
            height = int(line[line.find("=")+1:line.find(";")])
        elif "btn_color" in line:
            btn_color = line[line.find("=")+2:line.find(";")]
        elif "only_days" in line:
            only_days = line[line.find("=")+2:line.find(";")]
    

try:
    with open("settings.txt", "r") as file:
        change_data(file)
except:
    with open("settings.txt", "w") as file:
        file.write("time_to_break = 3600; \nwidth = 1920; \nheight = 1080; \nselected_date = 2026/6/1; \nbtn_color = orange; \nonly_days = False;")
    with open("settings.txt", "r") as file:
        change_data(file)

difference = str(selected_date - today_date)
if difference == "0:00:00":
    remaining_days = 0
else:
    remaining_days = int(difference[:difference.find(" ")])

app = tk.Tk()
app.title("reminder")
app.geometry(f"{width}x{height}")

font = tkFont.Font(family="Arial", size=normal_size)
font1 = tkFont.Font(family="Arial", size=large_size)
button_font = tkFont.Font(family="Arial", size=20)


def disable_exit():
    pass

def open_settings():
    global font,font1

    pref = tk.Tk()
    pref.title("settings")
    pref.geometry(f"800x400")


    with open("settings.txt", "r") as file:
        lines = file.readlines()

    values_list = []
    empty_= None

    def open_edit(btn,col,row,pady=10, width=4):
        nonlocal values_list, empty_
        btn.destroy()
        if btn == date_btn:
            def save_pref():
                nonlocal values_list
                empty_ = {f"{btn}":(year.get(), month.get(), day.get())}
                values_list.append(empty_)
                save_button.destroy()

            year = tk.Entry(frame, font=font1, width=4)
            year.grid(column=2, row=4, pady= 10)

            slash = tk.Label(frame, text="/")
            slash.grid(column=3, row=4)

            month = tk.Entry(frame,font=font1, width=2)
            month.grid(column=4, row=4, pady= 10)

            slash = tk.Label(frame, text="/")
            slash.grid(column=5, row=4)

            day = tk.Entry(frame,font=font1, width=2)
            day.grid(column=6, row=4, pady= 10)

            save_button = tk.Button(frame, text="+", command=lambda:save_pref())
            save_button.grid(column=col+5, row=row)
        else:
            def save_pref():
                nonlocal values_list
                values_list.append(empty_.get())
                print(values_list)
                save_button.destroy()

            empty_ = tk.Entry(frame, font=font1, width=width)
            empty_.grid(column=col, row=row, pady=pady)

            save_button = tk.Button(frame, text="+", command=lambda:save_pref())
            save_button.grid(column=col+1, row=row)
        
    frame = tk.Frame(
        pref,
    )
    frame.pack(fill="x")

    time_t_b = tk.Label(frame, text=lines[0][:lines[0].find("_")].capitalize() + " " + lines[0][lines[0].find("_")+1:lines[0].rfind("_")] +  " "  + lines[0][lines[0].rfind("_")+1:lines[0].find("=")-1])
    time_t_b.grid(column=1, row=1)

    time_btn = tk.Button(frame, font=font, width=4, text=lines[0][lines[0].find("=")+1:lines[0].find(";")]+" ",command=lambda:open_edit(time_btn, 2,1,10),border=0)
    time_btn.grid(column=2, row=1, pady= 10)


    wdth = tk.Label(frame, font=font1, text=lines[1][:lines[1].find("=")-1].capitalize())
    wdth.grid(column=1, row=2)

    width_btn = tk.Button(frame, font=font, width=4, text=lines[1][lines[1].find("=")+1:lines[1].find(";")]+" ",command=lambda:open_edit(width_btn, 2,2,10),border=0)
    width_btn.grid(column=2, row=2, pady= 10)


    hght = tk.Label(frame, font=font1, text=lines[2][:lines[2].find("=")-1].capitalize())
    hght.grid(column=1, row=3)

    hght_btn = tk.Button(frame, font=font, width=4, text=lines[2][lines[2].find("=")+1:lines[2].find(";")]+" ",command=lambda:open_edit(hght_btn, 2,3,10),border=0)
    hght_btn.grid(column=2, row=3, pady= 10)


    date = tk.Label(frame,text = lines[3][:lines[3].find("_")].capitalize() + " " + lines[3][lines[3].find("_")+1:lines[3].find("=")-1])
    date.grid(column=1, row=4, padx= 10)

    date_btn = tk.Button(frame, font=font, width=10, text=lines[3][lines[3].find("=")+1:lines[3].find(";")]+" ",command=lambda:open_edit(date_btn, 2,4,10),border=0)
    date_btn.grid(column=2, row=4, pady= 10)


    color = tk.Label(frame,text = lines[4][:lines[4].find("_")].capitalize() + " " + lines[4][lines[4].find("_")+1:lines[4].find("=")-1])
    color.grid(column=1, row=5, padx= 10)

    color_btn = tk.Button(frame, font=font, width=6, text=lines[4][lines[4].find("=")+1:lines[4].find(";")]+" ",command=lambda:open_edit(color_btn,2,5,10,width=6),border=0)
    color_btn.grid(column=2, row=5, pady= 10)


    # activate = tk.StringVar()
    # activate.set(False)
    # on_rdb = tk.Radiobutton(frame, text='On', variable=activate, value=True)
    # on_rdb.grid(row=6, column=1)
    # off_rdb = tk.Radiobutton(frame, text='Off', variable=activate, value=False)
    # off_rdb.grid(row=6, column=2)

    def close_settings():
        nonlocal pref, values_list
        print(values_list)
        pref.destroy()

    close_button = tk.Button(frame, text="Save", command=lambda:close_settings())
    close_button.grid(column=1, row=7)
    


def destroy_frame():
    global font, only_days
    app.destroy()
    if only_days == "On":
        time.sleep(time_to_break)
        a = 0
        while a<10:
            root = tk.Tk()
            root.title("reminder")
            root.geometry(f"{width}x{height}")
            cba = tk.Label(root,text=f"Take a break", font=font)
            cba.pack(pady=height/3)
            root.mainloop()
            time.sleep(time_to_break)
            a += 1

# app.protocol("WM_DELETE_WINDOW", disable_exit) # Привязать пользовательскую функцию к событию закрытия
# app.resizable(0,0) # убирает возможности менять размер по х и у
# app.overrideredirect(True) # убирает верхнюю строку управления

if remaining_days > 0:
    if abs(remaining_days) == 1:
        days_var = "day"
    else:
        days_var = "days"
    abc = tk.Label(app,text=f"{remaining_days} {days_var} left",font=font)
elif remaining_days == 0:
    abc = tk.Label(app,text=f"{remaining_days} days left\nIt's today",font=font)
else:
    if abs(remaining_days) == 1:
        days_var = "day"
    else:
        days_var = "days"
    abc = tk.Label(app,text=f"It was {abs(remaining_days)} {days_var} ago",font=font)
abc.pack(pady=height/3)



close_button_remind = tk.Button(app, text="x", command=destroy_frame, width=10, font=button_font, background=btn_color)
close_button_remind.pack(pady=10)


settings_button = tk.Button(app, text="settings", command=open_settings, width=10, font=button_font, background="lightgreen")
settings_button.pack(pady=10)

# file_path = askopenfilename() # для открытия окна выбора файла

app.mainloop()