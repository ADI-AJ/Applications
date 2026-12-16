import tkinter as tk

#Predefining the urls
SAMPLE_URLS = ["/Users/adi/Applications/Gmail.app","/Users/adi/Applications/Google Calendar.app","/Applications/Sublime Text.app"]

#Action to perform when either the apps or urls button is clicked
def open_apps_window(root):
    new_window = tk.Toplevel(root) #Create a new window
    new_window.title("APPs")
    new_window.geometry("400x500")

    #Display URLs as list
    listbox = tk.Listbox(new_window)
    listbox.pack(pady=20)

    for url in SAMPLE_URLS:
        listbox.insert(tk.END,url)