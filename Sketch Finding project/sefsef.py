import requests
from PIL import Image, ImageTk
import io
import tkinter as tk
from tkinter import messagebox

def something():
    # Your Shutterstock credentials
    CLIENT_ID = "1qvtNV3tIMx8ZsGKpF18gAAETjIE7gAG"
    CLIENT_SECRET = "lh31fwva3wLnLdkB"

    # Colors from your screenshot
    COLOR_MAIN_BG = "#ECF0F1"  # light gray main background
    COLOR_TITLE = "black"
    COLOR_TEXT = "black"

    def search_shutterstock(query, per_page=5):
        url = "https://api.shutterstock.com/v2/images/search"
        params = {"query": query, "per_page": per_page}
        resp = requests.get(url, params=params, auth=(CLIENT_ID, CLIENT_SECRET))
        resp.raise_for_status()
        return resp.json()

    def perform_search_updated():
        query = entry.get().strip()
        if not query:
            messagebox.showwarning("Input Error", "Please enter a search query.")
            return
        # Clear previous images inside img_container
        for widget in img_container.winfo_children():
            widget.destroy()

        try:
            results = search_shutterstock(query, per_page=10)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch images:\n{e}")
            return

        if not results.get("data"):
            messagebox.showinfo("No Results", "No images found for this query.")
            return

        # Display images horizontally inside img_container
        for idx, item in enumerate(results["data"]):
            img_url = item["assets"]["preview"]["url"]

            # Download image
            resp = requests.get(img_url)
            img_data = resp.content
            img = Image.open(io.BytesIO(img_data))
            img.thumbnail((180, 180))

            img_tk = ImageTk.PhotoImage(img)

            img_frame = tk.Frame(img_container, bd=2, relief="groove", bg=COLOR_MAIN_BG)
            img_frame.grid(row=0, column=idx, padx=5, pady=5)

            lbl = tk.Label(img_frame, image=img_tk, bg=COLOR_MAIN_BG)
            lbl.image = img_tk
            lbl.pack()

            tk.Label(img_frame, text=item["id"], bg=COLOR_MAIN_BG, fg=COLOR_TEXT).pack()


    # Create root window
    root = tk.Tk()
    root.title("Image Manager")
    root.geometry("900x600")
    root.minsize(800, 500)

    root.configure(bg=COLOR_MAIN_BG)

    # Since there's no sidebar, no need to configure multiple columns
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    # Main content frame fills whole window
    main_frame = tk.Frame(root, bg=COLOR_MAIN_BG)
    main_frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

    # Title in main area
    main_title = tk.Label(
        main_frame,
        text="Find Image from Database",
        font=("Helvetica", 14, "bold"),
        bg=COLOR_MAIN_BG,
        fg=COLOR_TITLE,
    )
    main_title.pack(pady=(0, 20))

    # Search input frame inside main frame
    input_frame = tk.Frame(main_frame, bg=COLOR_MAIN_BG)
    input_frame.pack(fill="x", pady=10)

    tk.Label(
        input_frame,
        text="Enter search query:",
        bg=COLOR_MAIN_BG,
        fg=COLOR_TEXT,
        font=("Helvetica", 11),
    ).pack(side=tk.LEFT, padx=(0, 10))

    entry = tk.Entry(input_frame, width=40, font=("Helvetica", 11))
    entry.pack(side=tk.LEFT, padx=(0, 10))
    entry.focus()

    search_btn = tk.Button(input_frame, text="Search", command=perform_search_updated, font=("Helvetica", 11))
    search_btn.pack(side=tk.LEFT)

    # Frame for images scrollable area
    images_frame = tk.Frame(main_frame, bg=COLOR_MAIN_BG)
    images_frame.pack(fill="both", expand=True, pady=15)

    # Add horizontal scrollbar
    canvas = tk.Canvas(images_frame, bg=COLOR_MAIN_BG, highlightthickness=0)
    canvas.pack(side="top", fill="both", expand=True)

    scroll_x = tk.Scrollbar(images_frame, orient='horizontal', command=canvas.xview)
    scroll_x.pack(side='bottom', fill='x')

    canvas.configure(xscrollcommand=scroll_x.set)

    # A frame inside canvas for images
    img_container = tk.Frame(canvas, bg=COLOR_MAIN_BG)
    canvas.create_window((0, 0), window=img_container, anchor='nw')

    def configure_canvas(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    img_container.bind("<Configure>", configure_canvas)

    root.mainloop()

#running the defined function above. 
something()
