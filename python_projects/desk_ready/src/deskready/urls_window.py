import tkinter as tk
import webbrowser

#Predefining the urls
SAMPLE_URLS = ["https://github.com","https://leetcode.com","https://news.google.com/"]

#Function to launch all urls
def launch_all():
    for url in SAMPLE_URLS:
        webbrowser.open_new_tab(url)

#Action to perform when either the apps or urls button is clicked
def open_urls_window(root):
    new_window = tk.Toplevel(root) #Create a new window
    new_window.title("URLs")
    new_window.geometry("400x500")

    #Display URLs as list
    listbox = tk.Listbox(new_window)
    listbox.pack(pady=20)

    for url in SAMPLE_URLS:
        listbox.insert(tk.END,url)

    #Button for launching all sites at once
    launch_button = tk.Button(new_window, text="Launch", command=lambda: launch_all(), font=("Arial",12))
    launch_button.pack(pady=10)

    #Button for editing a site
    edit_button = tk.Button(new_window, text="Edit", font=("Arial",12))
    edit_button.pack(pady=10)

