import tkinter as tk
import webbrowser

#Predefining the urls
SAMPLE_URLS = ["https://github.com","https://leetcode.com","https://news.google.com/"]

#Function to launch all urls
def launch_all():
    for url in SAMPLE_URLS:
        webbrowser.open_new_tab(url)

def open_edit_window():
    edit_window = tk.Toplevel()
    edit_window.title("Edit")
    edit_window.geometry("400x500")

    #Name text
    name_label = tk.Label(edit_window, text="Name", font=("Arial",16))
    name_label.pack(pady=20)

    #URL text
    url_label = tk.Label(edit_window, text="URL", font=("Arial", 16))
    url_label.pack(pady=20)

    #Schedule text
    schedule_label = tk.Label(edit_window, text="Schedule", font=("Arial",16))
    schedule_label.pack(pady=20)

    #Button for saving
    save_button = tk.Button(edit_window, text="Save", font=("Arial",12))
    save_button.pack(pady=10)

#Action to perform when either the apps or urls button is clicked
def open_urls_window(root):
    new_window = tk.Toplevel(root) #Create a new window
    new_window.title("URLs")
    new_window.geometry("400x500")

    #Display URLs as list
    listbox = tk.Listbox(new_window)
    listbox.pack(pady=20)
    listbox.bind("<Double-Button>",lambda event: open_edit_window())

    for url in SAMPLE_URLS:
        listbox.insert(tk.END,url)

    #Button for launching all sites at once
    launch_button = tk.Button(new_window, text="Launch", command=lambda: launch_all(), font=("Arial",12))
    launch_button.pack(pady=10)

    # #Button for editing a site
    # edit_button = tk.Button(new_window, text="Edit", font=("Arial",12))
    # edit_button.pack(pady=10)

