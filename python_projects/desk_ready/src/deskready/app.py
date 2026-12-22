import tkinter as tk
from urls_window import open_urls_window
from apps_window import open_apps_window

def main():

    # Creating main window (or imagine like a canvas) for the application
    root = tk.Tk()
    root.title("DeskReady") #Title of the app/window
    root.geometry("400x500") #Window size WxH in pixels

    #Label or initial Heading in the app window
    label=tk.Label(root, text="Hello!", font=("Arial",16)) #frame specifies which window this label belongs to
    label.pack(pady=20)

    #Predefining the urls
    SAMPLE_URLS = ["https://github.com","https://leetcode.com","https://news.google.com/"]

    #Button for apps window
    apps_button = tk.Button(root, text="Apps", command=lambda: open_apps_window(root), font=("Arial",12))
    apps_button.pack(pady=10)

    #Button for URLs window
    urls_button = tk.Button(root, text="URLs", command=lambda: open_urls_window(root), font=("Arial",12))
    urls_button.pack(pady=10)

    root.mainloop() #Eventloop required to keep the app interactive


#only run main() if this file is run directly (like python main.py), not if it's imported by another file
if __name__ == "__main__":
    main()