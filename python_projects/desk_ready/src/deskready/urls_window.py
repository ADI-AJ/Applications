import tkinter as tk
import webbrowser
import json

#The urls
# urls_list = [{"name":"Github","url":"https://github.com"},{"name":"Leetcode","url":"https://leetcode.com"},{"name":"Google news","url":"https://news.google.com/"}]
# urls_list = {"Github":"https://github.com","Leetcode":"https://leetcode.com","Google news":"https://news.google.com/"}
# urls_list=[]

#Function to make sure json file is in sync with any changes made the the urls_list dictionary
def json_sync():
    with open('python_projects/desk_ready/data/url_data.json','w') as f:
        json.dump(urls_list,f)
        
#if json files exits it urls_list dictionary will be created with the existing details or will create a the dictionary and file
try:
    with open('python_projects/desk_ready/data/url_data.json') as json_file:
        urls_list = json.load(json_file)
    print(urls_list, "from try")
except:
    urls_list = {}
    print(urls_list, "from except")
    json_sync()

#Function to launch all urls
def launch_all():
    for url in urls_list:
        webbrowser.open_new_tab(urls_list[url])

#Refresh
def refresh_list(listbox):
    listbox.delete(0,tk.END) #Clear the old list
    for url in urls_list:
        listbox.insert(tk.END,url)


def save_urls(listbox, edit_window, name, url, url_name):

    if url_name!=None:
        print(url_name, name, url)
        urls_list.pop(url_name)
        urls_list[name]=url
    else:
        urls_list[name] = url
    json_sync()
    refresh_list(listbox)
    edit_window.destroy()


def open_edit_window(listbox, url_name=None):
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

    # #Schedule text
    # schedule_label = tk.Label(edit_window, text="Schedule", font=("Arial",16))
    # schedule_label.pack(pady=20)

    if url_name is not None:
        name_text.insert(tk.END, url_name)
        url_text.insert(tk.END, urls_list[url_name])

    #Button for saving
    save_button = tk.Button(edit_window, text="Save", command=lambda: save_urls(listbox, edit_window, name_text.get(),url_text.get(),url_name), font=("Arial",12))
    save_button.pack(pady=10)

def delete_urls(listbox):
    to_delete = [listbox.get(i) for i in listbox.curselection()]
    for url_name in to_delete:
        urls_list.pop(url_name,None)
    json_sync()
    refresh_list(listbox)

#Action to perform when either the apps or urls button is clicked
def open_urls_window(root):

    url_window = tk.Toplevel(root) #Create a new window
    url_window.title("URLs")
    url_window.geometry("400x500")

    #Display URLs as list
    listbox = tk.Listbox(url_window, selectmode="multiple", exportselection=False)
    listbox.pack(pady=20)

    for url in urls_list:
        listbox.insert(tk.END,url)

    def on_double(event): 
        cs = listbox.curselection()
        if cs:
            open_edit_window(listbox,listbox.get(cs))

    

    listbox.bind("<Double-1>",on_double) #On double click of left mouse edit window opens

    #Button for launching all sites at once
    launch_button = tk.Button(url_window, text="Launch", command=launch_all, font=("Arial",12))
    launch_button.pack(pady=10)

    #Button for adding a site
    add_button = tk.Button(url_window, text="Add", command=lambda: open_edit_window(listbox), font=("Arial",12))
    add_button.pack(pady=10)

    #Button for deleting sites
    delete_button = tk.Button(url_window, text="Delete",command=lambda: delete_urls(listbox), font=("Arial",12))
    delete_button.pack(pady=10)
