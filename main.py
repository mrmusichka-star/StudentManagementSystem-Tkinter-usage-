import tkinter as tk
import tkinter.messagebox
from PIL import Image, ImageTk
import data

window = tk.Tk()
window.title("IRS - User Portal")
window.geometry("1280x720")
window.resizable(False, False)
window.iconbitmap("logo.ico")

global_images = []

image = Image.open("background.jpg")
bgimage = ImageTk.PhotoImage(image)
global_images.append(bgimage)

bgframe = tk.Label(window, image=bgimage)
bgframe.place(x=0, y=0)

is_shown = False

def set_up(window=window):
    login_frame = tk.Frame(window, bg="white")
    login_frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=500)

    irs_title_image = Image.open("title.png")
    irs_title_image = irs_title_image.resize((200, 95), Image.LANCZOS)
    irs_title_photo = ImageTk.PhotoImage(irs_title_image)
    global_images.append(irs_title_photo)
    
    irs_title_label = tk.Label(login_frame, image=irs_title_photo, bg="white")
    irs_title_label.pack(pady=20)

    welcome_text = tk.Label(login_frame, text="Welcome to IRS", font=("Roboto", 24, "bold"), bg="white", fg = "#1E659D")
    welcome_text.pack()

    welcome_text2 = tk.Label(login_frame, text="Log in to your account", font=("Roboto", 14), bg="white", fg = "#6C757D")
    welcome_text2.pack()

    login_section_btn = tk.Button(login_frame, text="Login", font=("Roboto", 14, "underline"), bg="white", fg="#1E659D", width=5, height=1, border = 0)
    login_section_btn.place(x=120, y=220)

    register_section_btn = tk.Button(login_frame, text="Register", font=("Roboto", 14, "underline"), bg="white", fg="#1E659D", width=7, height=1, border = 0, command = lambda : tkinter.messagebox.showerror("Register", "Will be available soon!"))
    register_section_btn.place(x=200, y=220)

    btns_colors_on = {"login_section": {"fg": "light gray", "bg": "white"}, "register_section": {"fg": "light gray", "bg": "white"},"login_btn" : {"fg": "white", "bg" : "#3B7EBA"}}
    btns_colors_off = {"login_section": {"fg": "#1E659D", "bg": "white"}, "register_section": {"fg": "#1E659D", "bg": "white"},"login_btn" : {"fg": "white", "bg" : "#1E659D"}}

    login_entry = tk.Entry(login_frame, font=("Roboto", 14), bg="white", fg="black", width=23, border = 1, relief = "sunken")
    login_entry.place(x=80, y=300)

    login_image = Image.open("user.png")
    login_image = login_image.resize((25, 25), Image.LANCZOS)
    flogin_image = ImageTk.PhotoImage(login_image)
    global_images.append(flogin_image)
    
    login_imglabel = tk.Label(login_frame, image = flogin_image, bg = "white")
    login_imglabel.place(x=35, y = 298)

    password_image = Image.open("password.png")
    password_image = password_image.resize((25, 25), Image.LANCZOS)
    fpassword_image = ImageTk.PhotoImage(password_image)
    global_images.append(fpassword_image)
    
    password_image1 = Image.open("password1.png")
    password_image1 = password_image1.resize((25, 25), Image.LANCZOS)
    fpassword_image1 = ImageTk.PhotoImage(password_image1)
    global_images.append(fpassword_image1)
    
    pass_imgbtn = tk.Button(login_frame, image = fpassword_image, bg = "white", border = 0, cursor = "hand2")
    pass_imgbtn.place(x=35, y = 343)

    password_entry = tk.Entry(login_frame, font=("Roboto", 14), bg="white", fg="black", width=23, border = 1, relief = "sunken", show = "*")
    password_entry.place(x=80, y=345)

    login_btn = tk.Button(login_frame, text="Login", font=("Roboto", 18), bg="#1E659D", fg="white", width=20, height=1)
    login_btn.place(x=53, y = 400)

    def toggle_password(event):
        global is_shown
        if not is_shown:
            pass_imgbtn.config(image=fpassword_image1)
            password_entry.config(show="")
            is_shown = True
        else:
            pass_imgbtn.config(image=fpassword_image)
            password_entry.config(show="*")
            is_shown = False

    def btn_on_cursor(event, btn_name):
        if btn_name in btns_colors_on:
            event.widget.config(**btns_colors_on[btn_name])

    def btn_off_cursor(event, btn_name):
        if btn_name in btns_colors_off:
            event.widget.config(**btns_colors_off[btn_name])

    def destroy():
        for i in window.winfo_children():
            if i != bgframe:
                i.destroy()

    def set_up_tf(parent_window):
        students_frame = tk.Frame(parent_window, bg="white")
        students_frame.place(relx=0.5, rely=0.5, anchor="center", width=450, height=650)
        
        title_label = tk.Label(students_frame, text="Student Management", font=("Arial", 16, "bold"), bg="white")
        title_label.pack(pady=15)
        
        student_listbox = tk.Listbox(students_frame, font=("Arial", 12), width=35, height=14)
        student_listbox.pack(pady=10)
        
        def load_students_to_list(listbox):
            listbox.delete(0, tk.END)
            data_dict = data.load_data()
            for user_id, user_data in data_dict.items():
                if user_data.get("state", "student") != "teacher":
                    login = user_data.get("login")
                    score = user_data.get("score", "0")
                    listbox.insert(tk.END, f"{login} (Score: {score})")

        load_students_to_list(student_listbox)
        
        def delete_selected_student():
            try:
                selected_index = student_listbox.curselection()[0]
                selected_item = student_listbox.get(selected_index)
                selected_login = selected_item.split(" (")[0]
                
                data_dict = data.load_data()
                user_key_to_delete = None
                for user_id, user_data in data_dict.items():
                    if user_data.get("login") == selected_login:
                        user_key_to_delete = user_id
                        break
                
                if user_key_to_delete:
                    del data_dict[user_key_to_delete]
                    import json
                    with open("data.json", "w", encoding="utf-8") as f:
                        json.dump(data_dict, f, indent=4, ensure_ascii=False)
                    student_listbox.delete(selected_index)
                    tkinter.messagebox.showinfo("Success", f"Student '{selected_login}' deleted.")
            except IndexError:
                tkinter.messagebox.showwarning("Warning", "Please select a student from the list to delete!")

        btn_delete = tk.Button(students_frame, text="Delete Student", bg="#ff4d4d", fg="white", font=("Arial", 11), command=delete_selected_student)
        btn_delete.pack(pady=5, fill="x", padx=40)

        def open_score_window():
            try:
                selected_index = student_listbox.curselection()[0]
                selected_item = student_listbox.get(selected_index)
                selected_login = selected_item.split(" (")[0]
                
                score_win = tk.Toplevel(parent_window)
                score_win.title("Change Score")
                score_win.geometry("300x200")
                score_win.config(bg="white")
                
                tk.Label(score_win, text=f"New score for {selected_login}:", bg="white", font=("Arial", 11)).pack(pady=10)
                score_entry = tk.Entry(score_win, font=("Arial", 11))
                score_entry.pack(pady=5)
                
                def save_score():
                    score_str = score_entry.get().strip()
                    if not score_str.isdigit():
                        tkinter.messagebox.showerror("Error", "Enter a valid integer score (0-100)!")
                        return
                    
                    new_score = int(score_str)
                    if 0 <= new_score <= 100: 
                        data_dict = data.load_data()
                        for user_id, user_data in data_dict.items():
                            if user_data.get("login") == selected_login:
                                user_data["score"] = str(new_score)
                                break
                    
                        import json
                        with open("data.json", "w", encoding="utf-8") as f:
                            json.dump(data_dict, f, indent=4, ensure_ascii=False)
                        
                        load_students_to_list(student_listbox)
                        tkinter.messagebox.showinfo("Success", "Score updated successfully!")
                        score_win.destroy()
                    else:
                        tkinter.messagebox.showerror("Error", "Enter a score between 0 and 100!")

                tk.Button(score_win, text="Save Score", bg="#2196F3", fg="white", font=("Arial", 11), command=save_score).pack(pady=15)
            except IndexError:
                tkinter.messagebox.showwarning("Warning", "Please select a student from the list to change score!")

        btn_score = tk.Button(students_frame, text="Change Score", bg="#2196F3", fg="white", font=("Arial", 11), command=open_score_window)
        btn_score.pack(pady=5, fill="x", padx=40)

        def open_add_window():
            add_win = tk.Toplevel(parent_window)
            add_win.title("Add Student")
            add_win.geometry("300x250")
            add_win.config(bg="white")
            
            tk.Label(add_win, text="Login:", bg="white", font=("Arial", 11)).pack(pady=5)
            login_entry_add = tk.Entry(add_win, font=("Arial", 11))
            login_entry_add.pack(pady=5)
            
            tk.Label(add_win, text="Password:", bg="white", font=("Arial", 11)).pack(pady=5)
            password_entry_add = tk.Entry(add_win, show="*", font=("Arial", 11))
            password_entry_add.pack(pady=5)
            
            def save_new_student():
                l = login_entry_add.get().strip()
                p = password_entry_add.get().strip()
                
                if not l or not p:
                    tkinter.messagebox.showerror("Error", "Fill in all fields!")
                    return
                    
                data_dict = data.load_data()
                new_id = f"user{len(data_dict) + 1}"
                while new_id in data_dict:
                    num = int(new_id.replace("user", "")) + 1
                    new_id = f"user{num}"
                    
                data.add_data(new_id, l, p, "student", "0")
                load_students_to_list(student_listbox)
                tkinter.messagebox.showinfo("Success", "Student successfully added!")
                add_win.destroy()

            tk.Button(add_win, text="Save", bg="#4CAF50", fg="white", font=("Arial", 11), command=save_new_student).pack(pady=15)

        btn_add = tk.Button(students_frame, text="Add Student", bg="#4CAF50", fg="white", font=("Arial", 11), command=open_add_window)
        btn_add.pack(pady=5, fill="x", padx=40)

        def exit_action():
            students_frame.destroy()
            set_up(parent_window)

        btn_exit = tk.Button(students_frame, text="Exit", bg="#9e9e9e", fg="white", font=("Arial", 11), command=exit_action)
        btn_exit.pack(pady=5, fill="x", padx=40)

    def set_up_student_portal(parent_window, student_data):
        student_frame = tk.Frame(parent_window, bg="white")
        student_frame.place(relx=0.5, rely=0.5, anchor="center", width=450, height=500)
        
        tk.Label(student_frame, text="Student Portal", font=("Roboto", 20, "bold"), bg="white", fg="#1E659D").pack(pady=20)
        tk.Label(student_frame, text=f"Welcome, {student_data.get('login')}!", font=("Roboto", 14), bg="white", fg="#6C757D").pack(pady=5)
        
        score_val = int(student_data.get("score", "0"))
        
        data_dict = data.load_data()
        total_score = 0
        student_count = 0
        for u_id, u_data in data_dict.items():
            if u_data.get("state", "student") != "teacher":
                total_score += int(u_data.get("score", "0"))
                student_count += 1
        
        avg_score = round(total_score / student_count, 1) if student_count > 0 else 0
        
        score_card = tk.Label(student_frame, text=f"Your Score: {score_val}", font=("Roboto", 16, "bold"), bg="#E3F2FD", fg="#0D47A1", width=25, height=2, relief="groove")
        score_card.pack(pady=20)
        
        avg_card = tk.Label(student_frame, text=f"Class Average Score: {avg_score}", font=("Roboto", 14, "bold"), bg="#F1F8E9", fg="#33691E", width=28, height=2, relief="groove")
        avg_card.pack(pady=10)
        
        def exit_action():
            student_frame.destroy()
            set_up(parent_window)

        btn_exit = tk.Button(student_frame, text="Exit", bg="#9e9e9e", fg="white", font=("Roboto", 12), width=15, command=exit_action)
        btn_exit.pack(pady=30)

    def login(event):
        if password_entry.get() != "" and login_entry.get() != "":
            data_dict = data.load_data()
            current_user_state = None
            login_success = False
            logged_user_data = None
            
            for user_id, user_data in data_dict.items():
                if user_data["login"] == login_entry.get() and user_data["password"] == password_entry.get():
                    current_user_state = user_data.get("state", "student")
                    logged_user_data = user_data
                    login_success = True
                    break  
            if login_success:
                if current_user_state == "teacher":
                    destroy()
                    set_up_tf(window)
                elif current_user_state == "student":
                    destroy()
                    set_up_student_portal(window, logged_user_data)
            else:
                tkinter.messagebox.showerror("Login", "Login or password is incorrect!")
        else:
            tkinter.messagebox.showerror("Login", "Please, fill all fields!")

    login_section_btn.bind("<Enter>", lambda event: btn_on_cursor(event, "login_section"))
    login_section_btn.bind("<Leave>", lambda event: btn_off_cursor(event, "login_section"))
    pass_imgbtn.bind("<Button-1>", toggle_password)

    register_section_btn.bind("<Enter>", lambda event: btn_on_cursor(event, "register_section"))
    register_section_btn.bind("<Leave>", lambda event: btn_off_cursor(event, "register_section"))

    login_btn.bind("<Enter>", lambda event: btn_on_cursor(event, "login_btn"))
    login_btn.bind("<Leave>", lambda event: btn_off_cursor(event, "login_btn"))
    login_btn.bind("<Button-1>", lambda event: login(event))

set_up()
window.mainloop()