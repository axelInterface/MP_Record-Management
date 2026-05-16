from tkinter import *
from tkinter import ttk
from conn import con
from tkinter import messagebox
import tkinter.font as tkFont


gui = Tk()
gui.geometry("850x700")
gui.title("Enterprise Record Management Console")
gui.configure(bg="#1e1e24") 

ID = None  


font_family = "Segoe UI"
lbl_font = tkFont.Font(family=font_family, size=11, weight="bold")
entry_font = tkFont.Font(family=font_family, size=11)
btn_font = tkFont.Font(family=font_family, size=10, weight="bold")
title_font = tkFont.Font(family=font_family, size=14, weight="bold")


style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", 
                background="#2a2a35", 
                foreground="#ffffff", 
                fieldbackground="#2a2a35", 
                rowheight=28,
                font=(font_family, 10))
style.configure("Treeview.Heading", 
                background="#00adb5", 
                foreground="#ffffff", 
                font=(font_family, 10, "bold"))
style.map("Treeview", background=[('selected', '#007a80')])



def search():
    try:
        s_search = kattxtsearch.get().strip()
        if s_search == "":
            messagebox.showwarning('System Alert', "Please enter a value to search.")
            kattxtsearch.focus_set()
            show()
        else:
            cursor = con.cursor()
            kattable.delete(*kattable.get_children())
            cursor.execute("SELECT ID, FNAME, LNAME, CPNO, EMAIL, AGE, COURSE FROM tbl_users WHERE FNAME LIKE %s", ('%' + s_search + '%',))
            rows = cursor.fetchall()

            for row in rows:
                kattable.insert("", "end", values=row)
            cursor.close()
    except Exception as e:
        print(f"Database Query Error: {e}")

def update():
    fname = kattxtfname.get().strip()
    lname = kattxtlname.get().strip()
    cpno = kattxtcpno.get().strip()
    email = kattxtemail.get().strip()
    age = kattxtage.get().strip()
    course = katcmbcourse.get().strip()

    if not ID:
        messagebox.showwarning("System Alert", "No record targeted. Select an index item from the matrix view first.")
        return

    try:
        cursor = con.cursor()
        query = "UPDATE tbl_users SET FNAME = %s, LNAME = %s, CPNO = %s, EMAIL = %s, AGE = %s, COURSE = %s WHERE ID = %s"
        cursor.execute(query, (fname, lname, cpno, email, int(age), course, int(ID)))
        con.commit()
        
        messagebox.showinfo("Success", "Repository entry updated successfully.")
        show()
        cursor.close()
        clear()
    except Exception as e:
        print(f"Database Modification Error: {e}")

def delete():
    if not ID:
        messagebox.showwarning("System Alert", "Please select a record from the matrix to drop.")
        return
        
    if messagebox.askyesno("Confirm Action", "Are you certain you want to purge this record index permanently?"):
        try:
            cursor = con.cursor()
            query = "DELETE FROM tbl_users WHERE ID = %s"
            cursor.execute(query, (int(ID),))
            con.commit()
            
            messagebox.showinfo("Registry Dropped", "Record cleared safely from memory database context.")
            show()
            cursor.close()
            clear()
        except Exception as e:
            print(f"Database Eviction Error: {e}")

def show():
    try:
        kattable.delete(*kattable.get_children())
        cursor = con.cursor()
        query = "SELECT ID, FNAME, LNAME, CPNO, EMAIL, AGE, COURSE FROM tbl_users"
        cursor.execute(query)
        rows = cursor.fetchall()
        for row in rows:
            kattable.insert("", "end", values=row)
        cursor.close()
    except Exception as e:
        print(f"Matrix Render Error: {e}")

def clear():
    kattxtfname.delete(0, END)
    kattxtlname.delete(0, END)
    kattxtcpno.delete(0, END)
    kattxtemail.delete(0, END)
    kattxtage.delete(0, END)
    katcmbcourse.set('')
    kattxtsearch.delete(0, END)
    global ID
    ID = None

def save():
    fname = kattxtfname.get().strip()
    lname = kattxtlname.get().strip()
    cpno = kattxtcpno.get().strip()
    email = kattxtemail.get().strip()
    age = kattxtage.get().strip()
    course = katcmbcourse.get().strip()
    
    if not (fname and lname and age):
        messagebox.showwarning("Validation Error", "Required transactional entries missing data values.")
        return

    try:
        cursor = con.cursor()
        query = "INSERT INTO tbl_users (FNAME, LNAME, CPNO, EMAIL, AGE, COURSE) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (fname, lname, cpno, email, int(age), course))
        con.commit()
        
        messagebox.showinfo("Success", "Information structured system payload saved successfully.")
        cursor.close()
        clear()
        show()
    except Exception as e:
        print(f"Data Write Failure: {e}")

def display_selected(event):
    clear()
    selected = kattable.selection()
    if not selected:
        return

    item = kattable.item(selected[0])
    global ID
    ID, FNAME, LNAME, CPNO, EMAIL, AGE, COURSE = item["values"]

    kattxtfname.insert(0, FNAME)
    kattxtlname.insert(0, LNAME)
    kattxtcpno.insert(0, CPNO)
    kattxtemail.insert(0, EMAIL)
    kattxtage.insert(0, AGE)
    katcmbcourse.set(COURSE)


# --- RENDER LAYER & INTERFACE SYSTEM VIEW ---

# Top Banner Header Block
header_frm = Frame(gui, bg="#00adb5", height=60)
header_frm.pack(fill=X)
header_lbl = Label(header_frm, text="RECORD INTERFACE MODULE", bg="#00adb5", fg="#ffffff", font=title_font)
header_lbl.pack(pady=15)

# Main Structural Containers
content_container = Frame(gui, bg="#1e1e24", padx=20, pady=20)
content_container.pack(fill=BOTH, expand=True)

# Upper Dynamic Workspace (Splits Inputs from Control Panels)
workspace_frm = Frame(content_container, bg="#1e1e24")
workspace_frm.pack(fill=X, pady=(0, 15))

# Data Input Form Panel
input_card_frm = LabelFrame(workspace_frm, text=" System Entity Registrations ", bg="#2a2a35", fg="#00adb5", font=lbl_font, padx=15, pady=15, bd=1, relief=SOLID)
input_card_frm.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))

# Standard Field Matrix Layout Config
fields = [
    ("First Name:", kattxtfname := Entry(input_card_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")),
    ("Last Name:", kattxtlname := Entry(input_card_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")),
    ("Phone Number:", kattxtcpno := Entry(input_card_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")),
    ("Email Address:", kattxtemail := Entry(input_card_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")),
    ("Age Metric:", kattxtage := Entry(input_card_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")),
]

for idx, (label_text, entry_widget) in enumerate(fields):
    lbl = Label(input_card_frm, text=label_text, font=lbl_font, bg="#2a2a35", fg="#eeeeee")
    lbl.grid(row=idx, column=0, sticky=W, pady=6, padx=(0, 10))
    entry_widget.grid(row=idx, column=1, sticky=EW, pady=6)
    input_card_frm.grid_columnconfigure(1, weight=1)

# Dropdown Selection Mapping Engine
lbl_course = Label(input_card_frm, text="Course Branch:", font=lbl_font, bg="#2a2a35", fg="#eeeeee")
lbl_course.grid(row=5, column=0, sticky=W, pady=6, padx=(0, 10))
katcmbcourse = ttk.Combobox(input_card_frm, font=entry_font, state="readonly")
katcmbcourse['values'] = ("BSIT", "BSCS", "BSEMC")
katcmbcourse.grid(row=5, column=1, sticky=EW, pady=6)

# Sidebar Action Hub Control Panel
control_hub_frm = LabelFrame(workspace_frm, text=" Processing Actions ", bg="#2a2a35", fg="#00adb5", font=lbl_font, padx=15, pady=15, bd=1, relief=SOLID)
control_hub_frm.pack(side=RIGHT, fill=BOTH, padx=(10, 0))

# Flat UI Style System Command Buttons
btn_save = Button(control_hub_frm, text="COMMIT DATA", font=btn_font, bg="#00adb5", fg="#ffffff", activebackground="#007a80", activeforeground="#ffffff", bd=0, cursor="hand2", width=18, pady=8, command=save)
btn_save.pack(pady=5)

btn_update = Button(control_hub_frm, text="MODIFY REGISTRY", font=btn_font, bg="#3e3e4f", fg="#00adb5", activebackground="#4e4e5f", activeforeground="#00adb5", bd=0, cursor="hand2", width=18, pady=8, command=update)
btn_update.pack(pady=5)

btn_clear = Button(control_hub_frm, text="RESET FIELDS", font=btn_font, bg="#3e3e4f", fg="#eeeeee", activebackground="#4e4e5f", activeforeground="#eeeeee", bd=0, cursor="hand2", width=18, pady=8, command=clear)
btn_clear.pack(pady=5)

btn_delete = Button(control_hub_frm, text="PURGE INDEX", font=btn_font, bg="#ff577f", fg="#ffffff", activebackground="#d43f66", activeforeground="#ffffff", bd=0, cursor="hand2", width=18, pady=8, command=delete)
btn_delete.pack(pady=5)

# Dedicated Modern Context Search Bar Block
search_bar_frm = Frame(content_container, bg="#2a2a35", bd=1, relief=SOLID, padx=10, pady=8)
search_bar_frm.pack(fill=X, pady=(0, 15))

lbl_search = Label(search_bar_frm, text="QUERY SEARCH ENGINE:", font=lbl_font, bg="#2a2a35", fg="#00adb5")
lbl_search.pack(side=LEFT, padx=(5, 10))

kattxtsearch = Entry(search_bar_frm, font=entry_font, bg="#3e3e4f", fg="#ffffff", insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#555566")
kattxtsearch.pack(side=LEFT, fill=X, expand=True, ipady=4, padx=(0, 10))

btn_search = Button(search_bar_frm, text="EXECUTE RUN", font=btn_font, bg="#00adb5", fg="#ffffff", activebackground="#007a80", bd=0, cursor="hand2", padx=15, command=search)
btn_search.pack(side=RIGHT)

# Matrix Presentation Workspace Panel (The Table View)
cols = ('ID', 'First Name', 'Last Name', 'Phone No.', 'Email Address', 'Age', 'Course')
kattable = ttk.Treeview(content_container, columns=cols, show="headings", height=10)
kattable.pack(fill=BOTH, expand=True)

# Custom Column Scaling Arrays
col_widths = {'ID': 45, 'First Name': 110, 'Last Name': 110, 'Phone No': 110, 'Email Address': 160, 'Age': 50, 'Course': 80}
for col in cols:
    kattable.heading(col, text=col.upper())
    width_key = 'Phone No' if col == 'Phone No.' else col
    kattable.column(col, width=col_widths.get(width_key, 100), anchor=CENTER if col in ['ID', 'Age', 'Course'] else W)

# --- RUN EVENT ENGINE STREAMS ---
show()
kattable.bind("<<TreeviewSelect>>", display_selected)
gui.mainloop()