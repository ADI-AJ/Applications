import tkinter as tk
import webbrowser

#The urls
# urls_list = [{"name":"Github","url":"https://github.com"},{"name":"Leetcode","url":"https://leetcode.com"},{"name":"Google news","url":"https://news.google.com/"}]
urls_list=[]
#Function to launch all urls
def launch_all():
    for url in urls_list:
        webbrowser.open_new_tab(url["url"])

def save_urls(root, url_window, edit_window, name, url):
    urls_list.append({"name":name, "url":url})
    edit_window.destroy()
    url_window.destroy()
    open_urls_window(root)


def open_edit_window(root, url_window):
    edit_window = tk.Toplevel()
    edit_window.title("Edit")
    edit_window.geometry("400x500")

    #Name text
    name_label = tk.Label(edit_window, text="Name", font=("Arial",16))
    name_label.pack(pady=10)

    name_text = tk.Entry(edit_window, width=30)
    name_text.pack(pady=5)

    #URL text
    url_label = tk.Label(edit_window, text="URL", font=("Arial", 16))
    url_label.pack(pady=20)

    url_text = tk.Entry(edit_window, width=30)
    url_text.pack()

    #Schedule text
    schedule_label = tk.Label(edit_window, text="Schedule", font=("Arial",16))
    schedule_label.pack(pady=20)

    #Button for saving
    save_button = tk.Button(edit_window, text="Save", command=lambda: save_urls(root, url_window, edit_window, name_text.get(),url_text.get()), font=("Arial",12))
    save_button.pack(pady=10)

#Action to perform when either the apps or urls button is clicked
def open_urls_window(root):
    url_window = tk.Toplevel(root) #Create a new window
    url_window.title("URLs")
    url_window.geometry("400x500")

    #Display URLs as list
    listbox = tk.Listbox(url_window)
    listbox.pack(pady=20)
    listbox.bind("<Double-Button>",lambda event: open_edit_window(root, url_window))

    for url in urls_list:
        listbox.insert(tk.END,url["url"])

    #Button for launching all sites at once
    launch_button = tk.Button(url_window, text="Launch", command=lambda: launch_all(), font=("Arial",12))
    launch_button.pack(pady=10)

    #Button for adding a site
    add_button = tk.Button(url_window, text="Add", command=lambda: open_edit_window(root,url_window), font=("Arial",12))
    add_button.pack(pady=10)

