# # # # def image_search_app():
# # # #     import os
# # # #     import tkinter as tk
# # # #     from tkinter import filedialog, messagebox
# # # #     from PIL import Image, ImageTk
# # # #     import imagehash

# # # #     # --- Logic functions ---
# # # #     def build_design_hashes(design_folder):
# # # #         design_hashes = {}
# # # #         for root, _, files in os.walk(design_folder):
# # # #             for filename in files:
# # # #                 if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
# # # #                     try:
# # # #                         img_path = os.path.join(root, filename)
# # # #                         img = Image.open(img_path)
# # # #                         hash_val = imagehash.phash(img)
# # # #                         design_hashes[img_path] = hash_val
# # # #                     except:
# # # #                         continue
# # # #         return design_hashes

# # # #     def find_similar_designs(query_image_path, design_hashes, top_n=5):
# # # #         query_img = Image.open(query_image_path)
# # # #         query_hash = imagehash.phash(query_img)
# # # #         distances = [(filepath, query_hash - hash_val) for filepath, hash_val in design_hashes.items()]
# # # #         distances.sort(key=lambda x: x[1])
# # # #         return distances[:top_n]

# # # #     # --- Redesigned GUI ---
# # # #     class ImageMatcherApp:
# # # #         def __init__(self, parent):   # parent = root of main app
# # # #             self.root = tk.Toplevel(parent)   # NEW → instead of Tk()
# # # #             self.root.title("Image Matcher")
# # # #             self.root.geometry("1100x700")
# # # #             self.root.configure(bg="#f0f2f5")

# # # #             self.design_folder = ""
# # # #             self.query_image_path = ""
# # # #             self.design_hashes = {}

# # # #             # --- Sidebar ---
# # # #             self.sidebar = tk.Frame(self.root, bg="#1f2937", width=250)
# # # #             self.sidebar.pack(side="left", fill="y")

# # # #             tk.Label(self.sidebar, text="ImageMatcher", bg="#1f2937", fg="white", font=("Helvetica", 20, "bold")).pack(pady=30)

# # # #             btn_style = {"font": ("Helvetica", 10, "bold"), "relief": "flat", "width": 25, "pady": 10}
# # # #             tk.Button(self.sidebar, text="Step 1: \n Select Design Folder", bg="#3b4252", fg="white", command=self.select_folder, **btn_style).pack(pady=10)
# # # #             tk.Button(self.sidebar, text="Step 2:  \n Select Query Image", bg="#3b4252", fg="white", command=self.select_query_image, **btn_style).pack(pady=10)
# # # #             tk.Button(self.sidebar, text="Step 3: \n Find Matches", bg="#a6cab0", fg="black", command=self.find_matches, **btn_style).pack(pady=10)

# # # #             # --- Main Area ---
# # # #             self.main_area = tk.Frame(self.root, bg="#f0f2f5")
# # # #             self.main_area.pack(side="left", fill="both", expand=True)

# # # #             # Query Image Preview
# # # #             self.query_card = tk.LabelFrame(self.main_area, text="Query Image", font=("Helvetica", 14, "bold"), bg="white", fg="#1f2937", bd=0, padx=10, pady=10)
# # # #             self.query_card.pack(pady=20, padx=20, anchor="n")

# # # #             self.query_label = tk.Label(self.query_card, text="No Query Image Selected", bg="#e5e7eb", width=40, height=12)
# # # #             self.query_label.pack(padx=10, pady=10)

# # # #             # Results (Scrollable)
# # # #             self.results_container = tk.LabelFrame(self.main_area, text="Top Matches", font=("Helvetica", 14, "bold"), bg="#f0f2f5", fg="#1f2937", bd=0, padx=10, pady=10)
# # # #             self.results_container.pack(fill="both", expand=True, padx=20, pady=10)

# # # #             self.canvas = tk.Canvas(self.results_container, bg="#f0f2f5", highlightthickness=0)
# # # #             self.scrollbar = tk.Scrollbar(self.results_container, orient="horizontal", command=self.canvas.xview)
# # # #             self.results_frame = tk.Frame(self.canvas, bg="#f0f2f5")

# # # #             self.results_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
# # # #             self.canvas.create_window((0, 0), window=self.results_frame, anchor="nw")
# # # #             self.canvas.configure(xscrollcommand=self.scrollbar.set)

# # # #             self.canvas.pack(side="top", fill="both", expand=True)
# # # #             self.scrollbar.pack(side="bottom", fill="x")

# # # #         # --- Button Functions ---
# # # #         def select_folder(self):
# # # #             folder = filedialog.askdirectory(parent=self.root)  # attach dialogs to child window
# # # #             if folder:
# # # #                 self.design_folder = folder
# # # #                 self.design_hashes = build_design_hashes(folder)
# # # #                 messagebox.showinfo("Success", f"✅ Loaded {len(self.design_hashes)} images from folder.", parent=self.root)

# # # #         def select_query_image(self):
# # # #             file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")], parent=self.root)
# # # #             if file_path:
# # # #                 self.query_image_path = file_path
# # # #                 img = Image.open(file_path)
# # # #                 img.thumbnail((300, 300))
# # # #                 img_tk = ImageTk.PhotoImage(img, master=self.root)  # 🔑 attach to self.root
# # # #                 self.query_label.config(image=img_tk, text="")
# # # #                 self.query_label.image = img_tk

# # # #         def find_matches(self):
# # # #             if not self.design_folder or not self.query_image_path:
# # # #                 messagebox.showerror("Error", "⚠️ Please select a folder and query image first.", parent=self.root)
# # # #                 return

# # # #             top_matches = find_similar_designs(self.query_image_path, self.design_hashes, top_n=5)

# # # #             # Clear previous results
# # # #             for widget in self.results_frame.winfo_children():
# # # #                 widget.destroy()

# # # #             # Display matches
# # # #             for idx, (filepath, diff) in enumerate(top_matches):
# # # #                 try:
# # # #                     img = Image.open(filepath)
# # # #                     img.thumbnail((180, 180))
# # # #                     img_tk = ImageTk.PhotoImage(img, master=self.root)

# # # #                     card = tk.Frame(self.results_frame, bd=0, bg="white", relief="raised")
# # # #                     card.grid(row=0, column=idx, padx=10, pady=10)

# # # #                     label_img = tk.Label(card, image=img_tk, bg="white")
# # # #                     label_img.image = img_tk
# # # #                     label_img.pack(padx=5, pady=5)

# # # #                     tk.Label(card, text=f"{os.path.basename(filepath)}\nDiff: {diff}", font=("Helvetica", 10), bg="white", wraplength=160).pack(pady=5)
# # # #                 except:
# # # #                     continue

# # # #     # --- Run as Toplevel inside main root ---
# # # #     ImageMatcherApp(root)


# # # # import tkinter as tk
# # # # from tkinter import ttk

# # # # # --- Main UI ---
# # # # root = tk.Tk()
# # # # root.title("Image Manager")
# # # # root.geometry("900x600")
# # # # root.configure(bg="#f5f5f5")  # Light gray background

# # # # # Sidebar frame
# # # # sidebar = tk.Frame(root, bg="#2c3e50", width=200)
# # # # sidebar.pack(side="left", fill="y")

# # # # # title in the sidebar
# # # # logo = tk.Label(sidebar, text="ImageHub", bg="#2c3e50", fg="white", font=("Helvetica", 18, "bold"))
# # # # logo.pack(pady=30)

# # # # # side navbar buttons
# # # # btn_style = {"bg": "#34495e", "fg": "white", "font": ("Helvetica", 10), "relief": "flat", "width": 25, "pady": 10}

# # # # def runningfile():
# # # #     import subprocess
# # # #     subprocess.run(["python", "E:\WebCrypto IT Solutions\Sketch Finding project\sefsef.py"]) 

# # # # # Buttons now call your backend functions
# # # # tk.Button(sidebar, text="Find Image from Database", command=image_search_app, **btn_style).pack(pady=10)
# # # # tk.Button(sidebar, text="Generate Image from Shutterstock", command=runningfile, **btn_style).pack(pady=10)

# # # # # Main content frame
# # # # content = tk.Frame(root, bg="#ecf0f1")
# # # # content.pack(side="left", fill="both", expand=True)

# # # # # Database Frame
# # # # database_frame = tk.Frame(content, bg="#ecf0f1")
# # # # database_frame.place(relwidth=1, relheight=1)

# # # # db_label = tk.Label(database_frame, text="Find Image from Database", font=("Helvetica", 16, "bold"), bg="#ecf0f1")
# # # # db_label.pack(pady=50)

# # # # # shutterstock Frame
# # # # shutterstock_frame = tk.Frame(content, bg="#ecf0f1")
# # # # shutterstock_frame.place(relwidth=1, relheight=1)

# # # # ss_label = tk.Label(shutterstock_frame, text="Generate Image from Shutterstock", font=("Helvetica", 16, "bold"), bg="#ecf0f1")
# # # # ss_label.pack(pady=50)

# # # # # Optional: start with database frame (UI only)
# # # # database_frame.tkraise()

# # # # root.mainloop()
# # # # #ending the function
# # # import os
# # # import sys
# # # from PyQt5.QtWidgets import (
# # #     QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout,
# # #     QHBoxLayout, QFileDialog, QStackedWidget, QScrollArea, QFrame, QMessageBox, QGridLayout
# # # )
# # # from PyQt5.QtGui import QPixmap
# # # from PyQt5.QtCore import Qt
# # # from PIL import Image
# # # import imagehash


# # # # --- Logic Functions ---
# # # def build_design_hashes(design_folder):
# # #     design_hashes = {}
# # #     for root, _, files in os.walk(design_folder):
# # #         for filename in files:
# # #             if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
# # #                 try:
# # #                     img_path = os.path.join(root, filename)
# # #                     img = Image.open(img_path)
# # #                     hash_val = imagehash.phash(img)
# # #                     design_hashes[img_path] = hash_val
# # #                 except:
# # #                     continue
# # #     return design_hashes


# # # def find_similar_designs(query_image_path, design_hashes, top_n=5):
# # #     query_img = Image.open(query_image_path)
# # #     query_hash = imagehash.phash(query_img)
# # #     distances = [(filepath, query_hash - hash_val) for filepath, hash_val in design_hashes.items()]
# # #     distances.sort(key=lambda x: x[1])
# # #     return distances[:top_n]


# # # # --- Main App ---
# # # class ImageManager(QMainWindow):
# # #     def __init__(self):
# # #         super().__init__()
# # #         self.setWindowTitle("Image Manager")
# # #         self.setGeometry(200, 100, 1200, 800)

# # #         self.design_folder = ""
# # #         self.query_image_path = ""
# # #         self.design_hashes = {}

# # #         # --- Sidebar ---
# # #         sidebar = QFrame()
# # #         sidebar.setFixedWidth(220)
# # #         sidebar.setStyleSheet("background-color: #2c3e50;")

# # #         sidebar_layout = QVBoxLayout()
# # #         sidebar_layout.setAlignment(Qt.AlignTop)

# # #         logo = QLabel("ImageHub")
# # #         logo.setStyleSheet("color: white; font-size: 20px; font-weight: bold;")
# # #         logo.setAlignment(Qt.AlignCenter)
# # #         sidebar_layout.addWidget(logo)

# # #         self.btn_db = QPushButton("Find Image from Database")
# # #         self.btn_shutter = QPushButton("Generate Image from Shutterstock")

# # #         for btn in [self.btn_db, self.btn_shutter]:
# # #             btn.setStyleSheet("""
# # #                 QPushButton {
# # #                     background-color: #34495e; color: white;
# # #                     padding: 12px; border: none; font-size: 14px;
# # #                 }
# # #                 QPushButton:hover {
# # #                     background-color: #3d566e;
# # #                 }
# # #             """)
# # #             sidebar_layout.addWidget(btn)

# # #         sidebar.setLayout(sidebar_layout)

# # #         # --- Pages ---
# # #         self.pages = QStackedWidget()

# # #         # Database Page
# # #         self.page_db = QWidget()
# # #         db_layout = QVBoxLayout()

# # #         self.query_label = QLabel("No Query Image Selected")
# # #         self.query_label.setAlignment(Qt.AlignCenter)
# # #         self.query_label.setStyleSheet("background:#ecf0f1; border:1px solid #ccc;")
# # #         self.query_label.setFixedHeight(250)

# # #         self.btn_select_folder = QPushButton("Step 1: Select Design Folder")
# # #         self.btn_select_query = QPushButton("Step 2: Select Query Image")
# # #         self.btn_find_matches = QPushButton("Step 3: Find Matches")

# # #         for b in [self.btn_select_folder, self.btn_select_query, self.btn_find_matches]:
# # #             b.setStyleSheet("padding:10px; font-weight:bold; background:#a6cab0;")

# # #         # Scroll area for results
# # #         self.scroll_area = QScrollArea()
# # #         self.scroll_area.setWidgetResizable(True)
# # #         self.results_container = QWidget()
# # #         self.results_layout = QGridLayout(self.results_container)
# # #         self.scroll_area.setWidget(self.results_container)

# # #         db_layout.addWidget(self.query_label)
# # #         db_layout.addWidget(self.btn_select_folder)
# # #         db_layout.addWidget(self.btn_select_query)
# # #         db_layout.addWidget(self.btn_find_matches)
# # #         db_layout.addWidget(self.scroll_area)

# # #         self.page_db.setLayout(db_layout)

# # #         # Shutterstock Page
# # #         self.page_shutter = QWidget()
# # #         shutter_layout = QVBoxLayout()
# # #         shutter_label = QLabel("Generate Image from Shutterstock")
# # #         shutter_label.setAlignment(Qt.AlignCenter)
# # #         shutter_label.setStyleSheet("font-size:18px; font-weight:bold;")
# # #         shutter_layout.addWidget(shutter_label)
# # #         self.page_shutter.setLayout(shutter_layout)

# # #         self.pages.addWidget(self.page_db)
# # #         self.pages.addWidget(self.page_shutter)

# # #         # --- Main Layout ---
# # #         main_layout = QHBoxLayout()
# # #         main_layout.addWidget(sidebar)
# # #         main_layout.addWidget(self.pages)

# # #         container = QWidget()
# # #         container.setLayout(main_layout)
# # #         self.setCentralWidget(container)

# # #         # --- Connections ---
# # #         self.btn_db.clicked.connect(lambda: self.pages.setCurrentWidget(self.page_db))
# # #         self.btn_shutter.clicked.connect(lambda: self.pages.setCurrentWidget(self.page_shutter))
# # #         self.btn_select_folder.clicked.connect(self.select_folder)
# # #         self.btn_select_query.clicked.connect(self.select_query_image)
# # #         self.btn_find_matches.clicked.connect(self.find_matches)

# # #     # --- Functions ---
# # #     def select_folder(self):
# # #         folder = QFileDialog.getExistingDirectory(self, "Select Design Folder")
# # #         if folder:
# # #             self.design_folder = folder
# # #             self.design_hashes = build_design_hashes(folder)
# # #             QMessageBox.information(self, "Success", f"✅ Loaded {len(self.design_hashes)} images from folder.")

# # #     def select_query_image(self):
# # #         file_path, _ = QFileDialog.getOpenFileName(self, "Select Query Image", "", "Images (*.png *.jpg *.jpeg *.bmp)")
# # #         if file_path:
# # #             self.query_image_path = file_path
# # #             pixmap = QPixmap(file_path).scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
# # #             self.query_label.setPixmap(pixmap)

# # #     def find_matches(self):
# # #         if not self.design_folder or not self.query_image_path:
# # #             QMessageBox.warning(self, "Error", "⚠️ Please select a folder and query image first.")
# # #             return

# # #         top_matches = find_similar_designs(self.query_image_path, self.design_hashes, top_n=5)

# # #         # Clear old results
# # #         for i in reversed(range(self.results_layout.count())):
# # #             widget = self.results_layout.itemAt(i).widget()
# # #             if widget:
# # #                 widget.deleteLater()

# # #         # Add new results
# # #         for idx, (filepath, diff) in enumerate(top_matches):
# # #             card = QFrame()
# # #             card.setStyleSheet("background:white; border:1px solid #ccc; padding:5px;")
# # #             card_layout = QVBoxLayout()

# # #             pixmap = QPixmap(filepath).scaled(180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation)
# # #             img_label = QLabel()
# # #             img_label.setPixmap(pixmap)
# # #             img_label.setAlignment(Qt.AlignCenter)

# # #             text = QLabel(f"{os.path.basename(filepath)}\nDiff: {diff}")
# # #             text.setAlignment(Qt.AlignCenter)

# # #             card_layout.addWidget(img_label)
# # #             card_layout.addWidget(text)
# # #             card.setLayout(card_layout)

# # #             self.results_layout.addWidget(card, 0, idx)


# # # if __name__ == "__main__":
# # #     app = QApplication(sys.argv)
# # #     window = ImageManager()
# # #     window.show()
# # #     sys.exit(app.exec_())
# # import os
# # import sys
# # import io
# # import requests
# # from PyQt5.QtWidgets import (
# #     QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout,
# #     QHBoxLayout, QFileDialog, QStackedWidget, QScrollArea, QFrame, QMessageBox,
# #     QGridLayout, QLineEdit
# # )
# # from PyQt5.QtGui import QPixmap, QImage
# # from PyQt5.QtCore import Qt
# # from PIL import Image
# # import imagehash


# # # --- Logic Functions ---
# # def build_design_hashes(design_folder):
# #     design_hashes = {}
# #     for root, _, files in os.walk(design_folder):
# #         for filename in files:
# #             if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
# #                 try:
# #                     img_path = os.path.join(root, filename)
# #                     img = Image.open(img_path)
# #                     hash_val = imagehash.phash(img)
# #                     design_hashes[img_path] = hash_val
# #                 except:
# #                     continue
# #     return design_hashes


# # def find_similar_designs(query_image_path, design_hashes, top_n=5):
# #     query_img = Image.open(query_image_path)
# #     query_hash = imagehash.phash(query_img)
# #     distances = [(filepath, query_hash - hash_val) for filepath, hash_val in design_hashes.items()]
# #     distances.sort(key=lambda x: x[1])
# #     return distances[:top_n]


# # def search_shutterstock(query, per_page=10):
# #     CLIENT_ID = "1qvtNV3tIMx8ZsGKpF18gAAETjIE7gAG"
# #     CLIENT_SECRET = "lh31fwva3wLnLdkB"
# #     url = "https://api.shutterstock.com/v2/images/search"
# #     params = {"query": query, "per_page": per_page}
# #     resp = requests.get(url, params=params, auth=(CLIENT_ID, CLIENT_SECRET))
# #     resp.raise_for_status()
# #     return resp.json()


# # # --- Main App ---
# # class ImageManager(QMainWindow):
# #     def __init__(self):
# #         super().__init__()
# #         self.setWindowTitle("Image Manager")
# #         self.setGeometry(200, 100, 1200, 800)

# #         self.design_folder = ""
# #         self.query_image_path = ""
# #         self.design_hashes = {}

# #         # --- Sidebar ---
# #         sidebar = QFrame()
# #         sidebar.setFixedWidth(250)
# #         sidebar.setStyleSheet("background-color: #2c3e50;")

# #         sidebar_layout = QVBoxLayout()
# #         sidebar_layout.setAlignment(Qt.AlignTop)

# #         logo = QLabel("ImageHub")
# #         logo.setStyleSheet("color: white; font-size: 17px; font-weight: bold;")
# #         logo.setAlignment(Qt.AlignCenter)
# #         sidebar_layout.addWidget(logo)

# #         self.btn_db = QPushButton("Find Image from Database")
# #         self.btn_shutter = QPushButton("Generate Image \nfrom Shutterstock")

# #         for btn in [self.btn_db, self.btn_shutter]:
# #             btn.setStyleSheet("""
# #                 QPushButton {
# #                     background-color: #34495e; color: white;
# #                     padding: 12px; border: none; font-size: 14px;
# #                 }
# #                 QPushButton:hover {
# #                     background-color: #3d566e;
# #                 }
# #             """)
# #             sidebar_layout.addWidget(btn)

# #         sidebar.setLayout(sidebar_layout)

# #         # --- Pages ---
# #         self.pages = QStackedWidget()

# #         # Database Page
# #         self.page_db = self.build_database_page()
# #         self.pages.addWidget(self.page_db)

# #         # Shutterstock Page
# #         self.page_shutter = self.build_shutterstock_page()
# #         self.pages.addWidget(self.page_shutter)

# #         # --- Main Layout ---
# #         main_layout = QHBoxLayout()
# #         main_layout.addWidget(sidebar)
# #         main_layout.addWidget(self.pages)

# #         container = QWidget()
# #         container.setLayout(main_layout)
# #         self.setCentralWidget(container)

# #         # --- Connections ---
# #         self.btn_db.clicked.connect(lambda: self.pages.setCurrentWidget(self.page_db))
# #         self.btn_shutter.clicked.connect(lambda: self.pages.setCurrentWidget(self.page_shutter))

# #     # ---------------- DATABASE PAGE ----------------
# #     def build_database_page(self):
# #         page = QWidget()
# #         layout = QVBoxLayout()

# #         self.query_label = QLabel("No Query Image Selected")
# #         self.query_label.setAlignment(Qt.AlignCenter)
# #         self.query_label.setStyleSheet("background:#ecf0f1; border:1px solid #ccc;")
# #         self.query_label.setFixedHeight(250)

# #         self.btn_select_folder = QPushButton("Step 1: Select Design Folder")
# #         self.btn_select_query = QPushButton("Step 2: Select Query Image")
# #         self.btn_find_matches = QPushButton("Step 3: Find Matches")

# #         for b in [self.btn_select_folder, self.btn_select_query, self.btn_find_matches]:
# #             b.setStyleSheet("padding:10px; font-weight:bold; background:#a6cab0;")

# #         # Scroll area for results
# #         self.scroll_area = QScrollArea()
# #         self.scroll_area.setWidgetResizable(True)
# #         self.results_container = QWidget()
# #         self.results_layout = QGridLayout(self.results_container)
# #         self.scroll_area.setWidget(self.results_container)

# #         layout.addWidget(self.query_label)
# #         layout.addWidget(self.btn_select_folder)
# #         layout.addWidget(self.btn_select_query)
# #         layout.addWidget(self.btn_find_matches)
# #         layout.addWidget(self.scroll_area)

# #         page.setLayout(layout)

# #         # Button connections
# #         self.btn_select_folder.clicked.connect(self.select_folder)
# #         self.btn_select_query.clicked.connect(self.select_query_image)
# #         self.btn_find_matches.clicked.connect(self.find_matches)

# #         return page

# #     # ---------------- SHUTTERSTOCK PAGE ----------------
# #     def build_shutterstock_page(self):
# #         page = QWidget()
# #         layout = QVBoxLayout()

# #         title = QLabel("Generate Image from Shutterstock")
# #         title.setAlignment(Qt.AlignCenter)
# #         title.setStyleSheet("font-size:18px; font-weight:bold;")
# #         layout.addWidget(title)

# #         # Input field + button
# #         input_layout = QHBoxLayout()
# #         self.query_entry = QLineEdit()
# #         self.query_entry.setPlaceholderText("Enter search query...")
# #         self.search_btn = QPushButton("Search")
# #         self.search_btn.setStyleSheet("padding:8px; background:#a6cab0; font-weight:bold;")
# #         input_layout.addWidget(self.query_entry)
# #         input_layout.addWidget(self.search_btn)
# #         layout.addLayout(input_layout)

# #         # Scrollable area for images
# #         self.scroll_area_shutter = QScrollArea()
# #         self.scroll_area_shutter.setWidgetResizable(True)
# #         self.shutter_container = QWidget()
# #         self.shutter_layout = QHBoxLayout(self.shutter_container)
# #         self.scroll_area_shutter.setWidget(self.shutter_container)
# #         layout.addWidget(self.scroll_area_shutter)

# #         # connect button
# #         self.search_btn.clicked.connect(self.perform_shutter_search)

# #         page.setLayout(layout)
# #         return page

# #     # ---------------- DATABASE FUNCTIONS ----------------
# #     def select_folder(self):
# #         folder = QFileDialog.getExistingDirectory(self, "Select Design Folder")
# #         if folder:
# #             self.design_folder = folder
# #             self.design_hashes = build_design_hashes(folder)
# #             QMessageBox.information(self, "Success", f"✅ Loaded {len(self.design_hashes)} images from folder.")

# #     def select_query_image(self):
# #         file_path, _ = QFileDialog.getOpenFileName(self, "Select Query Image", "", "Images (*.png *.jpg *.jpeg *.bmp)")
# #         if file_path:
# #             self.query_image_path = file_path
# #             pixmap = QPixmap(file_path).scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
# #             self.query_label.setPixmap(pixmap)

# #     def find_matches(self):
# #         if not self.design_folder or not self.query_image_path:
# #             QMessageBox.warning(self, "Error", "⚠️ Please select a folder and query image first.")
# #             return

# #         top_matches = find_similar_designs(self.query_image_path, self.design_hashes, top_n=5)

# #         # Clear old results
# #         for i in reversed(range(self.results_layout.count())):
# #             widget = self.results_layout.itemAt(i).widget()
# #             if widget:
# #                 widget.deleteLater()

# #         # Add new results
# #         for idx, (filepath, diff) in enumerate(top_matches):
# #             card = QFrame()
# #             card.setStyleSheet("background:white; border:1px solid #ccc; padding:5px;")
# #             card_layout = QVBoxLayout()

# #             pixmap = QPixmap(filepath).scaled(180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation)
# #             img_label = QLabel()
# #             img_label.setPixmap(pixmap)
# #             img_label.setAlignment(Qt.AlignCenter)

# #             text = QLabel(f"{os.path.basename(filepath)}\nDiff: {diff}")
# #             text.setAlignment(Qt.AlignCenter)

# #             card_layout.addWidget(img_label)
# #             card_layout.addWidget(text)
# #             card.setLayout(card_layout)

# #             self.results_layout.addWidget(card, 0, idx)

# #     # ---------------- SHUTTERSTOCK FUNCTIONS ----------------
# #     def perform_shutter_search(self):
# #         query = self.query_entry.text().strip()
# #         if not query:
# #             QMessageBox.warning(self, "Input Error", "Please enter a search query.")
# #             return

# #         try:
# #             results = search_shutterstock(query, per_page=10)
# #         except Exception as e:
# #             QMessageBox.critical(self, "Error", f"Failed to fetch images:\n{e}")
# #             return

# #         # Clear old results
# #         for i in reversed(range(self.shutter_layout.count())):
# #             widget = self.shutter_layout.itemAt(i).widget()
# #             if widget:
# #                 widget.deleteLater()

# #         if not results.get("data"):
# #             QMessageBox.information(self, "No Results", "No images found for this query.")
# #             return

# #         # Display images horizontally
# #         for item in results["data"]:
# #             img_url = item["assets"]["preview"]["url"]
# #             resp = requests.get(img_url)
# #             img_data = resp.content
# #             image = QImage.fromData(img_data)
# #             pixmap = QPixmap.fromImage(image).scaled(180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation)

# #             card = QFrame()
# #             card.setStyleSheet("background:white; border:1px solid #ccc; padding:5px;")
# #             card_layout = QVBoxLayout()

# #             img_label = QLabel()
# #             img_label.setPixmap(pixmap)
# #             img_label.setAlignment(Qt.AlignCenter)

# #             text = QLabel(f"ID: {item['id']}")
# #             text.setAlignment(Qt.AlignCenter)

# #             card_layout.addWidget(img_label)
# #             card_layout.addWidget(text)
# #             card.setLayout(card_layout)

# #             self.shutter_layout.addWidget(card)


# # if __name__ == "__main__":
# #     app = QApplication(sys.argv)
# #     window = ImageManager()
# #     window.show()
# #     sys.exit(app.exec_())
# # import os
# # import sys
# # import io
# # import requests
# # from PyQt5.QtWidgets import (
# #     QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout,
# #     QHBoxLayout, QFileDialog, QStackedWidget, QScrollArea, QFrame, QMessageBox,
# #     QGridLayout, QLineEdit, QSizePolicy
# # )
# # from PyQt5.QtGui import QPixmap, QImage, QFont, QPalette, QColor
# # from PyQt5.QtCore import Qt, QTimer
# # from PIL import Image
# # import imagehash


# # # --- Logic Functions ---
# # def build_design_hashes(design_folder):
# #     """Build hash database from design folder"""
# #     design_hashes = {}
# #     for root, _, files in os.walk(design_folder):
# #         for filename in files:
# #             if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
# #                 try:
# #                     img_path = os.path.join(root, filename)
# #                     img = Image.open(img_path)
# #                     hash_val = imagehash.phash(img)
# #                     design_hashes[img_path] = hash_val
# #                 except:
# #                     continue
# #     return design_hashes


# # def find_similar_designs(query_image_path, design_hashes, top_n=5):
# #     """Find similar designs using perceptual hashing"""
# #     query_img = Image.open(query_image_path)
# #     query_hash = imagehash.phash(query_img)
# #     distances = [(filepath, query_hash - hash_val) for filepath, hash_val in design_hashes.items()]
# #     distances.sort(key=lambda x: x[1])
# #     return distances[:top_n]


# # def search_shutterstock_mock(query, per_page=6):
# #     """Mock Shutterstock API - replace with real API credentials"""
# #     # Mock data - in real implementation, use actual Shutterstock API
# #     mock_results = []
# #     for i in range(per_page):
# #         mock_results.append({
# #             'id': f'mock_{i}',
# #             'title': f'Professional {query} Design #{i+1}',
# #             'assets': {
# #                 'preview': {
# #                     'url': f'https://picsum.photos/400/300?random={hash(query) + i}'
# #                 }
# #             },
# #             'tags': [query.lower(), 'professional', 'design'],
# #             'dimensions': '1920×1080'
# #         })
# #     return {'data': mock_results}


# # class ModernButton(QPushButton):
# #     """Custom button with modern styling"""
# #     def __init__(self, text, primary=False):
# #         super().__init__(text)
# #         self.primary = primary
# #         self.setup_style()
    
# #     def setup_style(self):
# #         if self.primary:
# #             self.setStyleSheet("""
# #                 QPushButton {
# #                     background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                         stop:0 #3b82f6, stop:1 #8b5cf6);
# #                     color: white;
# #                     border: none;
# #                     border-radius: 8px;
# #                     padding: 12px 24px;
# #                     font-weight: bold;
# #                     font-size: 14px;
# #                 }
# #                 QPushButton:hover {
# #                     background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                         stop:0 #2563eb, stop:1 #7c3aed);
# #                 }
# #                 QPushButton:pressed {
# #                     background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                         stop:0 #1d4ed8, stop:1 #6d28d9);
# #                 }
# #                 QPushButton:disabled {
# #                     background: #e5e7eb;
# #                     color: #9ca3af;
# #                 }
# #             """)
# #         else:
# #             self.setStyleSheet("""
# #                 QPushButton {
# #                     background: white;
# #                     color: #374151;
# #                     border: 2px solid #e5e7eb;
# #                     border-radius: 8px;
# #                     padding: 12px 24px;
# #                     font-weight: 500;
# #                     font-size: 14px;
# #                 }
# #                 QPushButton:hover {
# #                     border-color: #3b82f6;
# #                     background: #f8fafc;
# #                 }
# #                 QPushButton:pressed {
# #                     background: #f1f5f9;
# #                 }
# #             """)


# # class ModernCard(QFrame):
# #     """Modern card component with shadow effect"""
# #     def __init__(self):
# #         super().__init__()
# #         self.setStyleSheet("""
# #             QFrame {
# #                 background: white;
# #                 border-radius: 12px;
# #                 border: 1px solid #e5e7eb;
# #             }
# #         """)
# #         self.setContentsMargins(0, 0, 0, 0)


# # class ImageManager(QMainWindow):
# #     def __init__(self):
# #         super().__init__()
# #         self.setWindowTitle("ImageHub - Professional Image Discovery")
# #         self.setGeometry(200, 100, 1400, 900)
# #         self.setStyleSheet("background-color: #f8fafc;")

# #         # Data storage
# #         self.design_folder = ""
# #         self.query_image_path = ""
# #         self.design_hashes = {}

# #         # Setup UI
# #         self.setup_ui()
# #         self.setup_connections()

# #     def setup_ui(self):
# #         """Setup the main UI components"""
# #         # Main container
# #         main_widget = QWidget()
# #         self.setCentralWidget(main_widget)
# #         main_layout = QHBoxLayout(main_widget)
# #         main_layout.setContentsMargins(0, 0, 0, 0)

# #         # Sidebar
# #         self.sidebar = self.create_sidebar()
# #         main_layout.addWidget(self.sidebar)

# #         # Main content area
# #         self.content_stack = QStackedWidget()
# #         self.content_stack.setStyleSheet("background: #f8fafc;")
        
# #         # Create pages
# #         self.database_page = self.create_database_page()
# #         self.stock_page = self.create_stock_page()
        
# #         self.content_stack.addWidget(self.database_page)
# #         self.content_stack.addWidget(self.stock_page)
        
# #         main_layout.addWidget(self.content_stack, 1)

# #     def create_sidebar(self):
# #         """Create the modern sidebar"""
# #         sidebar = QFrame()
# #         sidebar.setFixedWidth(280)
# #         sidebar.setStyleSheet("""
# #             QFrame {
# #                 background: #1f2937;
# #                 border-right: 1px solid #374151;
# #             }
# #         """)

# #         layout = QVBoxLayout(sidebar)
# #         layout.setContentsMargins(32, 32, 32, 32)
# #         layout.setSpacing(24)

# #         # Logo section
# #         logo_container = QWidget()
# #         logo_layout = QVBoxLayout(logo_container)
# #         logo_layout.setContentsMargins(0, 0, 0, 0)

# #         logo = QLabel("ImageHub")
# #         logo.setStyleSheet("""
# #             QLabel {
# #                 color: white;
# #                 font-size: 24px;
# #                 font-weight: bold;
# #                 background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
# #                     stop:0 #3b82f6, stop:1 #8b5cf6);
# #                 -webkit-background-clip: text;
# #                 border: none;
# #             }
# #         """)
# #         logo.setAlignment(Qt.AlignCenter)

# #         subtitle = QLabel("Discover & Match Images")
# #         subtitle.setStyleSheet("""
# #             QLabel {
# #                 color: #9ca3af;
# #                 font-size: 14px;
# #                 border: none;
# #             }
# #         """)
# #         subtitle.setAlignment(Qt.AlignCenter)

# #         logo_layout.addWidget(logo)
# #         logo_layout.addWidget(subtitle)
# #         layout.addWidget(logo_container)

# #         # Navigation buttons
# #         nav_container = QWidget()
# #         nav_layout = QVBoxLayout(nav_container)
# #         nav_layout.setContentsMargins(0, 0, 0, 0)
# #         nav_layout.setSpacing(12)

# #         self.btn_database = self.create_nav_button(
# #             "Find Similar Images", 
# #             "Search local database", 
# #             True
# #         )
# #         self.btn_stock = self.create_nav_button(
# #             "Stock Images", 
# #             "Browse Shutterstock", 
# #             False
# #         )

# #         nav_layout.addWidget(self.btn_database)
# #         nav_layout.addWidget(self.btn_stock)
# #         layout.addWidget(nav_container)

# #         # Spacer
# #         layout.addStretch()

# #         # Footer
# #         footer = QLabel("Professional Image Discovery")
# #         footer.setStyleSheet("""
# #             QLabel {
# #                 color: #6b7280;
# #                 font-size: 12px;
# #                 padding: 16px 0;
# #                 border-top: 1px solid #374151;
# #                 border-left: none;
# #                 border-right: none;
# #                 border-bottom: none;
# #             }
# #         """)
# #         footer.setAlignment(Qt.AlignCenter)
# #         layout.addWidget(footer)

# #         return sidebar

# #     def create_nav_button(self, title, subtitle, active=False):
# #         """Create navigation button"""
# #         btn = QPushButton()
# #         btn.setFixedHeight(64)
        
# #         if active:
# #             btn.setStyleSheet("""
# #                 QPushButton {
# #                     background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                         stop:0 #3b82f6, stop:1 #8b5cf6);
# #                     color: white;
# #                     border: none;
# #                     border-radius: 12px;
# #                     text-align: left;
# #                     padding: 12px 16px;
# #                     font-weight: 600;
# #                 }
# #                 QPushButton:hover {
# #                     background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                         stop:0 #2563eb, stop:1 #7c3aed);
# #                 }
# #             """)
# #         else:
# #             btn.setStyleSheet("""
# #                 QPushButton {
# #                     background: transparent;
# #                     color: #d1d5db;
# #                     border: none;
# #                     border-radius: 12px;
# #                     text-align: left;
# #                     padding: 12px 16px;
# #                     font-weight: 500;
# #                 }
# #                 QPushButton:hover {
# #                     background: #374151;
# #                     color: white;
# #                 }
# #             """)
        
# #         btn.setText(f"{title}\n{subtitle}")
# #         return btn

# #     def create_database_page(self):
# #         """Create the database search page"""
# #         page = QWidget()
# #         page.setStyleSheet("background: #f8fafc;")
        
# #         # Main scroll area
# #         scroll = QScrollArea()
# #         scroll.setWidgetResizable(True)
# #         scroll.setStyleSheet("border: none; background: #f8fafc;")
        
# #         # Content container
# #         content = QWidget()
# #         layout = QVBoxLayout(content)
# #         layout.setContentsMargins(48, 48, 48, 48)
# #         layout.setSpacing(24)

# #         # Header
# #         header = QWidget()
# #         header_layout = QVBoxLayout(header)
# #         header_layout.setContentsMargins(0, 0, 0, 0)
# #         header_layout.setSpacing(8)

# #         title = QLabel("Find Similar Images")
# #         title.setStyleSheet("""
# #             QLabel {
# #                 font-size: 32px;
# #                 font-weight: bold;
# #                 color: #111827;
# #             }
# #         """)
# #         title.setAlignment(Qt.AlignCenter)

# #         subtitle = QLabel("Upload an image to find similar designs in your local database")
# #         subtitle.setStyleSheet("""
# #             QLabel {
# #                 font-size: 16px;
# #                 color: #6b7280;
# #             }
# #         """)
# #         subtitle.setAlignment(Qt.AlignCenter)

# #         header_layout.addWidget(title)
# #         header_layout.addWidget(subtitle)
# #         layout.addWidget(header)

# #         # Query image upload card
# #         self.query_card = self.create_query_upload_card()
# #         layout.addWidget(self.query_card)

# #         # Control buttons
# #         controls = self.create_database_controls()
# #         layout.addWidget(controls)

# #         # Results area
# #         self.results_card = self.create_results_card()
# #         layout.addWidget(self.results_card)

# #         scroll.setWidget(content)
        
# #         page_layout = QVBoxLayout(page)
# #         page_layout.setContentsMargins(0, 0, 0, 0)
# #         page_layout.addWidget(scroll)

# #         return page

# #     def create_query_upload_card(self):
# #         """Create query image upload card"""
# #         card = ModernCard()
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(24, 24, 24, 24)

# #         # Title
# #         title = QLabel("Query Image")
# #         title.setStyleSheet("""
# #             QLabel {
# #                 font-size: 18px;
# #                 font-weight: 600;
# #                 color: #111827;
# #                 margin-bottom: 16px;
# #             }
# #         """)
# #         layout.addWidget(title)

# #         # Upload area
# #         self.upload_area = QFrame()
# #         self.upload_area.setMinimumHeight(300)
# #         self.upload_area.setStyleSheet("""
# #             QFrame {
# #                 border: 2px dashed #d1d5db;
# #                 border-radius: 12px;
# #                 background: #f9fafb;
# #             }
# #             QFrame:hover {
# #                 border-color: #3b82f6;
# #                 background: #eff6ff;
# #             }
# #         """)

# #         upload_layout = QVBoxLayout(self.upload_area)
# #         upload_layout.setAlignment(Qt.AlignCenter)

# #         self.upload_label = QLabel("Select an image to search for similar designs")
# #         self.upload_label.setStyleSheet("""
# #             QLabel {
# #                 color: #6b7280;
# #                 font-size: 16px;
# #             }
# #         """)
# #         self.upload_label.setAlignment(Qt.AlignCenter)

# #         self.upload_btn = ModernButton("Choose Image")
# #         self.upload_btn.setFixedWidth(150)

# #         upload_layout.addWidget(self.upload_label)
# #         upload_layout.addSpacing(16)
# #         upload_layout.addWidget(self.upload_btn)

# #         layout.addWidget(self.upload_area)
# #         return card

# #     def create_database_controls(self):
# #         """Create database control buttons"""
# #         container = QWidget()
# #         layout = QHBoxLayout(container)
# #         layout.setSpacing(16)

# #         # Control cards
# #         folder_card = self.create_control_card("Select Design Folder", "📁")
# #         query_card = self.create_control_card("Select Query Image", "🖼️")
# #         search_card = self.create_control_card("Find Matches", "🔍", True)

# #         self.folder_btn = folder_card.findChild(QPushButton)
# #         self.query_btn = query_card.findChild(QPushButton)
# #         self.search_btn = search_card.findChild(QPushButton)

# #         layout.addWidget(folder_card)
# #         layout.addWidget(query_card)
# #         layout.addWidget(search_card)

# #         return container

# #     def create_control_card(self, text, icon, primary=False):
# #         """Create control card with button"""
# #         card = ModernCard()
# #         card.setFixedHeight(120)
        
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(16, 16, 16, 16)
# #         layout.setAlignment(Qt.AlignCenter)

# #         btn = ModernButton(f"{icon}\n{text}", primary)
# #         btn.setFixedSize(160, 80)
        
# #         layout.addWidget(btn)
# #         return card

# #     def create_results_card(self):
# #         """Create results display card"""
# #         card = ModernCard()
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(24, 24, 24, 24)

# #         title = QLabel("Similar Images Found")
# #         title.setStyleSheet("""
# #             QLabel {
# #                 font-size: 18px;
# #                 font-weight: 600;
# #                 color: #111827;
# #                 margin-bottom: 16px;
# #             }
# #         """)
# #         layout.addWidget(title)

# #         # Results scroll area
# #         self.results_scroll = QScrollArea()
# #         self.results_scroll.setWidgetResizable(True)
# #         self.results_scroll.setMinimumHeight(300)
# #         self.results_scroll.setStyleSheet("border: none;")

# #         self.results_container = QWidget()
# #         self.results_layout = QHBoxLayout(self.results_container)
# #         self.results_scroll.setWidget(self.results_container)

# #         layout.addWidget(self.results_scroll)
# #         card.hide()  # Initially hidden
        
# #         return card

# #     def create_stock_page(self):
# #         """Create stock images search page"""
# #         page = QWidget()
# #         page.setStyleSheet("background: #f8fafc;")
        
# #         # Main scroll area
# #         scroll = QScrollArea()
# #         scroll.setWidgetResizable(True)
# #         scroll.setStyleSheet("border: none; background: #f8fafc;")
        
# #         # Content container
# #         content = QWidget()
# #         layout = QVBoxLayout(content)
# #         layout.setContentsMargins(48, 48, 48, 48)
# #         layout.setSpacing(24)

# #         # Header
# #         header = QWidget()
# #         header_layout = QVBoxLayout(header)
# #         header_layout.setContentsMargins(0, 0, 0, 0)
# #         header_layout.setSpacing(8)

# #         title = QLabel("Stock Image Search")
# #         title.setStyleSheet("""
# #             QLabel {
# #                 font-size: 32px;
# #                 font-weight: bold;
# #                 color: #111827;
# #             }
# #         """)
# #         title.setAlignment(Qt.AlignCenter)

# #         subtitle = QLabel("Discover professional stock images from Shutterstock")
# #         subtitle.setStyleSheet("""
# #             QLabel {
# #                 font-size: 16px;
# #                 color: #6b7280;
# #             }
# #         """)
# #         subtitle.setAlignment(Qt.AlignCenter)

# #         header_layout.addWidget(title)
# #         header_layout.addWidget(subtitle)
# #         layout.addWidget(header)

# #         # Search card
# #         search_card = self.create_search_card()
# #         layout.addWidget(search_card)

# #         # Stock results
# #         self.stock_results_card = self.create_stock_results_card()
# #         layout.addWidget(self.stock_results_card)

# #         scroll.setWidget(content)
        
# #         page_layout = QVBoxLayout(page)
# #         page_layout.setContentsMargins(0, 0, 0, 0)
# #         page_layout.addWidget(scroll)

# #         return page

# #     def create_search_card(self):
# #         """Create search input card"""
# #         card = ModernCard()
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(24, 24, 24, 24)

# #         search_layout = QHBoxLayout()
        
# #         self.search_input = QLineEdit()
# #         self.search_input.setPlaceholderText("Search for images... (e.g., business, nature, technology)")
# #         self.search_input.setStyleSheet("""
# #             QLineEdit {
# #                 padding: 12px 16px;
# #                 font-size: 16px;
# #                 border: 2px solid #e5e7eb;
# #                 border-radius: 8px;
# #                 background: white;
# #             }
# #             QLineEdit:focus {
# #                 border-color: #3b82f6;
# #                 outline: none;
# #             }
# #         """)
# #         self.search_input.setMinimumHeight(48)

# #         self.stock_search_btn = ModernButton("🔍 Search", True)
# #         self.stock_search_btn.setFixedWidth(120)
# #         self.stock_search_btn.setMinimumHeight(48)

# #         search_layout.addWidget(self.search_input)
# #         search_layout.addWidget(self.stock_search_btn)
        
# #         layout.addLayout(search_layout)
# #         return card

# #     def create_stock_results_card(self):
# #         """Create stock results display card"""
# #         card = ModernCard()
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(24, 24, 24, 24)

# #         # Results scroll area
# #         self.stock_scroll = QScrollArea()
# #         self.stock_scroll.setWidgetResizable(True)
# #         self.stock_scroll.setMinimumHeight(400)
# #         self.stock_scroll.setStyleSheet("border: none;")

# #         self.stock_container = QWidget()
# #         self.stock_layout = QGridLayout(self.stock_container)
# #         self.stock_layout.setSpacing(16)
# #         self.stock_scroll.setWidget(self.stock_container)

# #         layout.addWidget(self.stock_scroll)
# #         card.hide()  # Initially hidden
        
# #         return card

# #     def setup_connections(self):
# #         """Setup button connections"""
# #         # Sidebar navigation
# #         self.btn_database.clicked.connect(lambda: self.switch_page(0))
# #         self.btn_stock.clicked.connect(lambda: self.switch_page(1))
        
# #         # Database page connections
# #         self.upload_btn.clicked.connect(self.select_query_image)
        
# #         # Stock page connections
# #         self.stock_search_btn.clicked.connect(self.perform_stock_search)
# #         self.search_input.returnPressed.connect(self.perform_stock_search)

# #     def switch_page(self, index):
# #         """Switch between pages and update navigation"""
# #         self.content_stack.setCurrentIndex(index)
        
# #         # Update button styles
# #         if index == 0:
# #             self.btn_database.setStyleSheet(self.get_active_nav_style())
# #             self.btn_stock.setStyleSheet(self.get_inactive_nav_style())
# #         else:
# #             self.btn_database.setStyleSheet(self.get_inactive_nav_style())
# #             self.btn_stock.setStyleSheet(self.get_active_nav_style())

# #     def get_active_nav_style(self):
# #         return """
# #             QPushButton {
# #                 background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                     stop:0 #3b82f6, stop:1 #8b5cf6);
# #                 color: white;
# #                 border: none;
# #                 border-radius: 12px;
# #                 text-align: left;
# #                 padding: 12px 16px;
# #                 font-weight: 600;
# #             }
# #             QPushButton:hover {
# #                 background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
# #                     stop:0 #2563eb, stop:1 #7c3aed);
# #             }
# #         """

# #     def get_inactive_nav_style(self):
# #         return """
# #             QPushButton {
# #                 background: transparent;
# #                 color: #d1d5db;
# #                 border: none;
# #                 border-radius: 12px;
# #                 text-align: left;
# #                 padding: 12px 16px;
# #                 font-weight: 500;
# #             }
# #             QPushButton:hover {
# #                 background: #374151;
# #                 color: white;
# #             }
# #         """

# #     def select_folder(self):
# #         """Select design folder"""
# #         folder = QFileDialog.getExistingDirectory(self, "Select Design Folder")
# #         if folder:
# #             self.design_folder = folder
# #             self.design_hashes = build_design_hashes(folder)
# #             QMessageBox.information(self, "Success", f"✅ Loaded {len(self.design_hashes)} images from folder.")

# #     def select_query_image(self):
# #         """Select query image"""
# #         file_path, _ = QFileDialog.getOpenFileName(
# #             self, "Select Query Image", "", 
# #             "Images (*.png *.jpg *.jpeg *.bmp)"
# #         )
# #         if file_path:
# #             self.query_image_path = file_path
            
# #             # Update upload area with selected image
# #             pixmap = QPixmap(file_path).scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            
# #             # Clear upload area and add image
# #             for i in reversed(range(self.upload_area.layout().count())):
# #                 child = self.upload_area.layout().itemAt(i).widget()
# #                 if child:
# #                     child.deleteLater()
            
# #             img_label = QLabel()
# #             img_label.setPixmap(pixmap)
# #             img_label.setAlignment(Qt.AlignCenter)
            
# #             clear_btn = ModernButton("✕ Clear")
# #             clear_btn.clicked.connect(self.clear_query_image)
            
# #             layout = QVBoxLayout()
# #             layout.addWidget(img_label)
# #             layout.addWidget(clear_btn)
# #             layout.setAlignment(Qt.AlignCenter)
            
# #             self.upload_area.setLayout(layout)

# #     def clear_query_image(self):
# #         """Clear query image"""
# #         self.query_image_path = ""
        
# #         # Reset upload area
# #         for i in reversed(range(self.upload_area.layout().count())):
# #             child = self.upload_area.layout().itemAt(i).widget()
# #             if child:
# #                 child.deleteLater()
        
# #         layout = QVBoxLayout(self.upload_area)
# #         layout.setAlignment(Qt.AlignCenter)
        
# #         self.upload_label = QLabel("Select an image to search for similar designs")
# #         self.upload_label.setStyleSheet("color: #6b7280; font-size: 16px;")
# #         self.upload_label.setAlignment(Qt.AlignCenter)
        
# #         self.upload_btn = ModernButton("Choose Image")
# #         self.upload_btn.setFixedWidth(150)
# #         self.upload_btn.clicked.connect(self.select_query_image)
        
# #         layout.addWidget(self.upload_label)
# #         layout.addSpacing(16)
# #         layout.addWidget(self.upload_btn)

# #     def find_matches(self):
# #         """Find similar images (mock implementation)"""
# #         if not self.query_image_path:
# #             QMessageBox.warning(self, "Error", "⚠️ Please select a query image first.")
# #             return

# #         # Mock results
# #         mock_results = [
# #             ("design_001.jpg", 0.95),
# #             ("pattern_042.png", 0.89),
# #             ("layout_089.jpg", 0.82),
# #             ("mockup_156.png", 0.76),
# #             ("graphic_203.jpg", 0.71),
# #         ]
        
# #         # Clear previous results
# #         for i in reversed(range(self.results_layout.count())):
# #             child = self.results_layout.itemAt(i).widget()
# #             if child:
# #                 child.deleteLater()

# #         # Add new results
# #         for name, similarity in mock_results:
# #             result_card = self.create_result_card(
# #                 f"https://picsum.photos/400/300?random={hash(name)}", 
# #                 name, 
# #                 f"{int(similarity * 100)}% match"
# #             )
# #             self.results_layout.addWidget(result_card)

# #         # Show results card
# #         self.results_card.show()

# #     def create_result_card(self, image_url, name, similarity):
# #         """Create result card"""
# #         card = ModernCard()
# #         card.setFixedSize(200, 280)
        
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(12, 12, 12, 12)

# #         # Mock image (in real app, load from URL/path)
# #         img_label = QLabel()
# #         pixmap = QPixmap(300, 200)
# #         pixmap.fill(QColor("#e5e7eb"))
# #         img_label.setPixmap(pixmap.scaled(176, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
# #         img_label.setAlignment(Qt.AlignCenter)

# #         name_label = QLabel(name)
# #         name_label.setStyleSheet("font-weight: 600; font-size: 12px;")
# #         name_label.setWordWrap(True)

# #         similarity_label = QLabel(similarity)
# #         similarity_label.setStyleSheet("color: #6b7280; font-size: 12px;")

# #         layout.addWidget(img_label)
# #         layout.addWidget(name_label)
# #         layout.addWidget(similarity_label)

# #         return card

# #     def perform_stock_search(self):
# #         """Perform stock image search"""
# #         query = self.search_input.text().strip()
# #         if not query:
# #             QMessageBox.warning(self, "Input Error", "Please enter a search query.")
# #             return

# #         # Mock search results
# #         results = search_shutterstock_mock(query, 6)
        
# #         # Clear previous results
# #         for i in reversed(range(self.stock_layout.count())):
# #             child = self.stock_layout.itemAt(i).widget()
# #             if child:
# #                 child.deleteLater()

# #         # Add new results
# #         for idx, item in enumerate(results['data']):
# #             stock_card = self.create_stock_card(item)
# #             row = idx // 3
# #             col = idx % 3
# #             self.stock_layout.addWidget(stock_card, row, col)

# #         # Show results
# #         self.stock_results_card.show()

# #     def create_stock_card(self, item):
# #         """Create stock image card"""
# #         card = ModernCard()
# #         card.setFixedSize(280, 350)
        
# #         layout = QVBoxLayout(card)
# #         layout.setContentsMargins(0, 0, 0, 0)

# #         # Image container
# #         img_container = QWidget()
# #         img_container.setFixedHeight(200)
# #         img_container.setStyleSheet("background: #f3f4f6;")
        
# #         img_layout = QVBoxLayout(img_container)
# #         img_layout.setAlignment(Qt.AlignCenter)
        
# #         img_label = QLabel("📷")
# #         img_label.setStyleSheet("font-size: 48px;")
# #         img_label.setAlignment(Qt.AlignCenter)
# #         img_layout.addWidget(img_label)

# #         # Content
# #         content = QWidget()
# #         content_layout = QVBoxLayout(content)
# #         content_layout.setContentsMargins(16, 16, 16, 16)

# #         title = QLabel(item['title'])
# #         title.setStyleSheet("font-weight: 600; font-size: 14px;")
# #         title.setWordWrap(True)

# #         dimensions = QLabel(item['dimensions'])
# #         dimensions.setStyleSheet("color: #6b7280; font-size: 12px;")

# #         # Action buttons
# #         btn_layout = QHBoxLayout()
# #         btn_layout.setSpacing(8)

# #         preview_btn = ModernButton("👁️")
# #         preview_btn.setFixedSize(40, 32)
        
# #         download_btn = ModernButton("⬇️", True)
# #         download_btn.setFixedSize(40, 32)

# #         btn_layout.addWidget(preview_btn)
# #         btn_layout.addWidget(download_btn)
# #         btn_layout.addStretch()

# #         content_layout.addWidget(title)
# #         content_layout.addWidget(dimensions)
# #         content_layout.addSpacing(8)
# #         content_layout.addLayout(btn_layout)

# #         layout.addWidget(img_container)
# #         layout.addWidget(content)

# #         return card


# # def main():
# #     """Main application entry point"""
# #     app = QApplication(sys.argv)
    
# #     # Set application style
# #     app.setStyle('Fusion')
    
# #     # Apply dark theme to match modern design
# #     palette = QPalette()
# #     palette.setColor(QPalette.Window, QColor(248, 250, 252))
# #     palette.setColor(QPalette.WindowText, QColor(17, 24, 39))
# #     app.setPalette(palette)

# #     # Create and show main window
# #     window = ImageManager()
# #     window.show()

# #     sys.exit(app.exec_())


# # if __name__ == "__main__":
# #     main()
# # imagehub_refined.py
# import os
# import sys
# import io
# import requests
# from PIL import Image
# import imagehash

# from PyQt5.QtWidgets import (
#     QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout,
#     QHBoxLayout, QFileDialog, QStackedWidget, QScrollArea, QFrame, QMessageBox,
#     QGridLayout, QLineEdit, QSizePolicy, QSpacerItem
# )
# from PyQt5.QtGui import QPixmap, QImage, QFont, QPalette, QColor
# from PyQt5.QtCore import Qt

# # ----------------------
# # Utility / Logic
# # ----------------------
# def build_design_hashes(design_folder):
#     """Build perceptual hash map for images in a folder (walks recursively)."""
#     design_hashes = {}
#     for root, _, files in os.walk(design_folder):
#         for filename in files:
#             if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
#                 try:
#                     img_path = os.path.join(root, filename)
#                     with Image.open(img_path) as img:
#                         hash_val = imagehash.phash(img)
#                     design_hashes[img_path] = hash_val
#                 except Exception:
#                     # skip corrupted/unreadable files
#                     continue
#     return design_hashes


# def find_similar_designs(query_image_path, design_hashes, top_n=6):
#     """Return top_n similar design file paths sorted by phash distance."""
#     if not design_hashes:
#         return []

#     try:
#         with Image.open(query_image_path) as q:
#             q_hash = imagehash.phash(q)
#     except Exception:
#         return []

#     distances = []
#     for path, h in design_hashes.items():
#         try:
#             dist = q_hash - h
#             distances.append((path, dist))
#         except Exception:
#             continue
#     distances.sort(key=lambda x: x[1])  # smaller distance == more similar
#     # Return top_n as (path, distance)
#     return distances[:top_n]


# def search_shutterstock_mock(query, per_page=6):
#     """Mocked-up Shutterstock-like results with preview URLs (picsum)"""
#     mock_results = []
#     base = abs(hash(query)) % 10000
#     for i in range(per_page):
#         mock_results.append({
#             'id': f'mock_{i}',
#             'title': f'{query.title()} Design #{i+1}',
#             'assets': {'preview': {'url': f'https://picsum.photos/640/480?image={(base + i) % 1000}'}},
#             'tags': [query.lower(), 'professional', 'design'],
#             'dimensions': '1920×1080'
#         })
#     return {'data': mock_results}


# # ----------------------
# # UI Components
# # ----------------------
# class ModernButton(QPushButton):
#     def __init__(self, text, primary=False):
#         super().__init__(text)
#         self.primary = primary
#         self.setMinimumHeight(36)
#         self.setup_style()

#     def setup_style(self):
#         if self.primary:
#             self.setStyleSheet("""
#                 QPushButton {
#                     background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
#                         stop:0 #3b82f6, stop:1 #8b5cf6);
#                     color: white;
#                     border: none;
#                     border-radius: 8px;
#                     padding: 8px 12px;
#                     font-weight: 600;
#                 }
#                 QPushButton:hover { opacity: 0.95; }
#             """)
#         else:
#             self.setStyleSheet("""
#                 QPushButton {
#                     background: white;
#                     color: #374151;
#                     border: 1px solid #e5e7eb;
#                     border-radius: 8px;
#                     padding: 8px 12px;
#                     font-weight: 500;
#                 }
#                 QPushButton:hover {
#                     border-color: #3b82f6;
#                 }
#             """)


# class ModernCard(QFrame):
#     def __init__(self):
#         super().__init__()
#         self.setStyleSheet("""
#             QFrame {
#                 background: white;
#                 border-radius: 12px;
#                 border: 1px solid #e5e7eb;
#             }
#         """)
#         self.setContentsMargins(0, 0, 0, 0)


# # ----------------------
# # Main Window
# # ----------------------
# class ImageManager(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("ImageHub - Professional Image Discovery")
#         self.setGeometry(150, 60, 1400, 900)
#         self.setStyleSheet("background-color: #f8fafc;")

#         # State
#         self.design_folder = ""
#         self.query_image_path = ""
#         self.design_hashes = {}

#         self.setup_ui()
#         self.setup_connections()

#     def setup_ui(self):
#         # Root
#         main_widget = QWidget()
#         self.setCentralWidget(main_widget)
#         main_layout = QHBoxLayout(main_widget)
#         main_layout.setContentsMargins(0, 0, 0, 0)

#         # Sidebar
#         self.sidebar = self.create_sidebar()
#         main_layout.addWidget(self.sidebar)

#         # Content stack (pages)
#         self.content_stack = QStackedWidget()
#         self.content_stack.setStyleSheet("background: #f8fafc;")
#         self.database_page = self.create_database_page()
#         self.stock_page = self.create_stock_page()

#         self.content_stack.addWidget(self.database_page)
#         self.content_stack.addWidget(self.stock_page)

#         main_layout.addWidget(self.content_stack, 1)

#     def create_sidebar(self):
#         sidebar = QFrame()
#         sidebar.setFixedWidth(300)
#         sidebar.setStyleSheet("""
#             QFrame { background: #0f1724; border-right: 1px solid #111827; }
#         """)
#         layout = QVBoxLayout(sidebar)
#         layout.setContentsMargins(28, 28, 28, 28)
#         layout.setSpacing(18)

#         logo = QLabel("ImageHub")
#         logo.setStyleSheet("color: white; font-size: 28px; font-weight: 700;")
#         logo.setAlignment(Qt.AlignCenter)
#         layout.addWidget(logo)

#         subtitle = QLabel("Discover & Match Images")
#         subtitle.setStyleSheet("color: #9ca3af; font-size: 13px;")
#         subtitle.setAlignment(Qt.AlignCenter)
#         layout.addWidget(subtitle)

#         layout.addSpacing(12)

#         # Nav buttons
#         self.btn_database = QPushButton("Find Similar Images\nSearch local database")
#         self.btn_database.setFixedHeight(72)
#         self.btn_database.setStyleSheet(self.get_active_nav_style())
#         self.btn_database.setCursor(Qt.PointingHandCursor)

#         self.btn_stock = QPushButton("Stock Images\nBrowse Shutterstock")
#         self.btn_stock.setFixedHeight(72)
#         self.btn_stock.setStyleSheet(self.get_inactive_nav_style())
#         self.btn_stock.setCursor(Qt.PointingHandCursor)

#         layout.addWidget(self.btn_database)
#         layout.addWidget(self.btn_stock)

#         layout.addStretch()

#         footer = QLabel("Professional Image Discovery")
#         footer.setStyleSheet("color: #6b7280; font-size: 12px;")
#         footer.setAlignment(Qt.AlignCenter)
#         layout.addWidget(footer)

#         return sidebar

#     def create_database_page(self):
#         page = QWidget()
#         page.setStyleSheet("background: transparent;")

#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none;")

#         content = QWidget()
#         v_layout = QVBoxLayout(content)
#         v_layout.setContentsMargins(48, 48, 48, 48)
#         v_layout.setSpacing(18)

#         # Header
#         title = QLabel("Find Similar Images")
#         title.setStyleSheet("font-size: 30px; font-weight: 700; color: #0f1724;")
#         title.setAlignment(Qt.AlignCenter)
#         v_layout.addWidget(title)

#         subtitle = QLabel("Upload an image to find similar designs in your local database")
#         subtitle.setStyleSheet("color: #6b7280; font-size: 14px;")
#         subtitle.setAlignment(Qt.AlignCenter)
#         v_layout.addWidget(subtitle)

#         # Query upload (card)
#         self.query_card = ModernCard()
#         q_layout = QVBoxLayout(self.query_card)
#         q_layout.setContentsMargins(20, 20, 20, 20)
#         q_layout.setSpacing(12)

#         q_title = QLabel("Query Image")
#         q_title.setStyleSheet("font-size: 16px; font-weight: 600; color: #111827;")
#         q_layout.addWidget(q_title)

#         # Use a stacked widget: index 0 = empty, index 1 = preview
#         self.upload_stack = QStackedWidget()
#         self.upload_stack.setMinimumHeight(320)
#         self.upload_stack.setStyleSheet("""
#             QStackedWidget { background: #f9fafb; border: 2px dashed #d1d5db; border-radius: 12px; }
#         """)

#         # Empty state
#         empty_widget = QWidget()
#         empty_layout = QVBoxLayout(empty_widget)
#         empty_layout.setAlignment(Qt.AlignCenter)
#         self.upload_label = QLabel("Select an image to search for similar designs")
#         self.upload_label.setStyleSheet("color: #6b7280; font-size: 15px;")
#         self.upload_label.setAlignment(Qt.AlignCenter)
#         empty_layout.addWidget(self.upload_label)
#         self.choose_btn = ModernButton("Choose Image")
#         self.choose_btn.setFixedWidth(170)
#         empty_layout.addSpacing(8)
#         empty_layout.addWidget(self.choose_btn)
#         empty_layout.addStretch()

#         # Preview state
#         preview_widget = QWidget()
#         preview_layout = QVBoxLayout(preview_widget)
#         preview_layout.setAlignment(Qt.AlignCenter)
#         self.preview_image_label = QLabel()
#         self.preview_image_label.setAlignment(Qt.AlignCenter)
#         self.preview_image_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
#         self.clear_btn = ModernButton("✕ Clear")
#         self.clear_btn.setFixedWidth(120)
#         preview_layout.addWidget(self.preview_image_label, 1)
#         preview_layout.addSpacing(8)
#         preview_layout.addWidget(self.clear_btn, 0, Qt.AlignCenter)

#         self.upload_stack.addWidget(empty_widget)
#         self.upload_stack.addWidget(preview_widget)

#         q_layout.addWidget(self.upload_stack)
#         v_layout.addWidget(self.query_card)

#         # Controls (3 cards horizontally)
#         controls_widget = QWidget()
#         controls_layout = QHBoxLayout(controls_widget)
#         controls_layout.setSpacing(16)

#         # Folder card
#         self.folder_card = ModernCard()
#         f_layout = QVBoxLayout(self.folder_card)
#         f_layout.setContentsMargins(12, 12, 12, 12)
#         f_layout.setAlignment(Qt.AlignCenter)
#         self.folder_btn = ModernButton("📁\nSelect Design Folder")
#         self.folder_btn.setFixedSize(180, 80)
#         f_layout.addWidget(self.folder_btn)

#         # Query select card (alternate entry)
#         self.qcard = ModernCard()
#         q2_layout = QVBoxLayout(self.qcard)
#         q2_layout.setContentsMargins(12, 12, 12, 12)
#         q2_layout.setAlignment(Qt.AlignCenter)
#         self.query_select_btn = ModernButton("🖼️\nSelect Query Image")
#         self.query_select_btn.setFixedSize(180, 80)
#         q2_layout.addWidget(self.query_select_btn)

#         # Find matches card
#         self.search_card = ModernCard()
#         s_layout = QVBoxLayout(self.search_card)
#         s_layout.setContentsMargins(12, 12, 12, 12)
#         s_layout.setAlignment(Qt.AlignCenter)
#         self.find_btn = ModernButton("🔍\nFind Matches", primary=True)
#         self.find_btn.setFixedSize(180, 80)
#         s_layout.addWidget(self.find_btn)

#         controls_layout.addWidget(self.folder_card)
#         controls_layout.addWidget(self.qcard)
#         controls_layout.addWidget(self.search_card)
#         v_layout.addWidget(controls_widget)

#         # Results card (hidden until results available)
#         self.results_card = ModernCard()
#         r_layout = QVBoxLayout(self.results_card)
#         r_layout.setContentsMargins(20, 20, 20, 20)

#         r_title = QLabel("Similar Images Found")
#         r_title.setStyleSheet("font-size: 16px; font-weight: 600; color: #111827;")
#         r_layout.addWidget(r_title)

#         self.results_scroll = QScrollArea()
#         self.results_scroll.setWidgetResizable(True)
#         self.results_container = QWidget()
#         self.results_layout = QHBoxLayout(self.results_container)
#         self.results_layout.setSpacing(12)
#         self.results_layout.setContentsMargins(4, 4, 4, 4)
#         self.results_scroll.setWidget(self.results_container)
#         r_layout.addWidget(self.results_scroll)

#         self.results_card.hide()
#         v_layout.addWidget(self.results_card)

#         v_layout.addStretch()
#         scroll.setWidget(content)

#         page_layout = QVBoxLayout(page)
#         page_layout.setContentsMargins(0, 0, 0, 0)
#         page_layout.addWidget(scroll)
#         return page

#     def create_stock_page(self):
#         page = QWidget()
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         content = QWidget()
#         v_layout = QVBoxLayout(content)
#         v_layout.setContentsMargins(48, 48, 48, 48)
#         v_layout.setSpacing(18)

#         title = QLabel("Stock Image Search")
#         title.setStyleSheet("font-size: 30px; font-weight: 700; color: #0f1724;")
#         title.setAlignment(Qt.AlignCenter)
#         v_layout.addWidget(title)

#         subtitle = QLabel("Discover professional stock images (mocked)")
#         subtitle.setStyleSheet("color: #6b7280; font-size: 14px;")
#         subtitle.setAlignment(Qt.AlignCenter)
#         v_layout.addWidget(subtitle)

#         # Search input
#         s_card = ModernCard()
#         s_layout = QHBoxLayout(s_card)
#         s_layout.setContentsMargins(16, 16, 16, 16)
#         self.search_input = QLineEdit()
#         self.search_input.setPlaceholderText("Search for images... (e.g., business, nature, technology)")
#         self.search_input.setMinimumHeight(40)
#         self.search_input.setStyleSheet("""
#             QLineEdit { padding: 8px; border: 1px solid #e5e7eb; border-radius: 8px; background: white; }
#             QLineEdit:focus { border-color: #3b82f6; }
#         """)
#         self.stock_search_btn = ModernButton("🔍 Search", primary=True)
#         self.stock_search_btn.setFixedWidth(120)
#         s_layout.addWidget(self.search_input)
#         s_layout.addWidget(self.stock_search_btn)
#         v_layout.addWidget(s_card)

#         # Stock results area (grid)
#         self.stock_results_card = ModernCard()
#         sr_layout = QVBoxLayout(self.stock_results_card)
#         sr_layout.setContentsMargins(16, 16, 16, 16)
#         self.stock_scroll = QScrollArea()
#         self.stock_scroll.setWidgetResizable(True)
#         self.stock_container = QWidget()
#         self.stock_grid = QGridLayout(self.stock_container)
#         self.stock_grid.setSpacing(16)
#         self.stock_scroll.setWidget(self.stock_container)
#         sr_layout.addWidget(self.stock_scroll)
#         self.stock_results_card.hide()
#         v_layout.addWidget(self.stock_results_card)

#         v_layout.addStretch()
#         scroll.setWidget(content)
#         page_layout = QVBoxLayout(page)
#         page_layout.addWidget(scroll)
#         return page

#     # ----------------------
#     # Connections
#     # ----------------------
#     def setup_connections(self):
#         # Sidebar
#         self.btn_database.clicked.connect(lambda: self.switch_page(0))
#         self.btn_stock.clicked.connect(lambda: self.switch_page(1))

#         # Upload area
#         self.choose_btn.clicked.connect(self.select_query_image)
#         self.query_select_btn.clicked.connect(self.select_query_image)
#         self.clear_btn.clicked.connect(self.clear_query_image)

#         # Controls
#         self.folder_btn.clicked.connect(self.select_folder)
#         self.find_btn.clicked.connect(self.find_matches)

#         # Stock search
#         self.stock_search_btn.clicked.connect(self.perform_stock_search)
#         self.search_input.returnPressed.connect(self.perform_stock_search)

#     # ----------------------
#     # Page switching & style helpers
#     # ----------------------
#     def switch_page(self, index):
#         self.content_stack.setCurrentIndex(index)
#         if index == 0:
#             self.btn_database.setStyleSheet(self.get_active_nav_style())
#             self.btn_stock.setStyleSheet(self.get_inactive_nav_style())
#         else:
#             self.btn_database.setStyleSheet(self.get_inactive_nav_style())
#             self.btn_stock.setStyleSheet(self.get_active_nav_style())

#     def get_active_nav_style(self):
#         return """
#             QPushButton {
#                 background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
#                     stop:0 #3b82f6, stop:1 #8b5cf6);
#                 color: white;
#                 border: none;
#                 border-radius: 10px;
#                 text-align: left;
#                 padding: 12px;
#                 font-weight: 600;
#             }
#         """

#     def get_inactive_nav_style(self):
#         return """
#             QPushButton {
#                 background: transparent;
#                 color: #cbd5e1;
#                 border: none;
#                 border-radius: 10px;
#                 text-align: left;
#                 padding: 12px;
#                 font-weight: 500;
#             }
#             QPushButton:hover { background: #111827; color: white; }
#         """

#     # ----------------------
#     # Actions
#     # ----------------------
#     def select_folder(self):
#         folder = QFileDialog.getExistingDirectory(self, "Select Design Folder")
#         if folder:
#             self.design_folder = folder
#             self.design_hashes = build_design_hashes(folder)
#             QMessageBox.information(self, "Loaded Folder", f"✅ Loaded {len(self.design_hashes)} images from:\n{folder}")

#     def select_query_image(self):
#         file_path, _ = QFileDialog.getOpenFileName(self, "Select Query Image", "", "Images (*.png *.jpg *.jpeg *.bmp *.gif)")
#         if not file_path:
#             return
#         self.query_image_path = file_path
#         # Load preview pixmap scaled nicely
#         pixmap = QPixmap(file_path)
#         if pixmap.isNull():
#             QMessageBox.warning(self, "Error", "Could not load selected image.")
#             return
#         display = pixmap.scaled(520, 420, Qt.KeepAspectRatio, Qt.SmoothTransformation)
#         self.preview_image_label.setPixmap(display)
#         # switch to preview state
#         self.upload_stack.setCurrentIndex(1)

#     def clear_query_image(self):
#         self.query_image_path = ""
#         self.preview_image_label.clear()
#         self.upload_stack.setCurrentIndex(0)

#     def find_matches(self):
#         if not self.query_image_path:
#             QMessageBox.warning(self, "No Query", "Please select a query image first.")
#             return

#         # If design_hashes available, use real phash matching
#         results = []
#         if self.design_hashes:
#             found = find_similar_designs(self.query_image_path, self.design_hashes, top_n=8)
#             # found items are (path, distance)
#             for path, dist in found:
#                 similarity_pct = max(0, 100 - dist * 10)  # rough mapping for display
#                 results.append({'type': 'local', 'path': path, 'score': int(similarity_pct)})
#         else:
#             # Mock results fallback: random picsum images
#             mock = search_shutterstock_mock("design", 6)['data']
#             for i, itm in enumerate(mock):
#                 results.append({'type': 'url', 'url': itm['assets']['preview']['url'], 'title': itm['title'], 'score': 70 - i*5})

#         # Clear previous results
#         for i in reversed(range(self.results_layout.count())):
#             w = self.results_layout.itemAt(i).widget()
#             if w:
#                 w.deleteLater()

#         # Add result cards
#         for r in results:
#             card = ModernCard()
#             card.setFixedSize(220, 260)
#             l = QVBoxLayout(card)
#             l.setContentsMargins(10, 10, 10, 10)
#             l.setSpacing(8)

#             thumb_label = QLabel()
#             thumb_label.setFixedHeight(140)
#             thumb_label.setAlignment(Qt.AlignCenter)

#             if r['type'] == 'local':
#                 p = r['path']
#                 pix = QPixmap(p)
#                 if pix.isNull():
#                     # placeholder
#                     pix = QPixmap(320, 180)
#                     pix.fill(QColor("#e5e7eb"))
#                 thumb = pix.scaled(200, 140, Qt.KeepAspectRatio, Qt.SmoothTransformation)
#                 thumb_label.setPixmap(thumb)
#                 name_label = QLabel(os.path.basename(p))
#             else:
#                 # load from url
#                 try:
#                     resp = requests.get(r['url'], timeout=6)
#                     resp.raise_for_status()
#                     qimg = QImage.fromData(resp.content)
#                     pix = QPixmap.fromImage(qimg)
#                     thumb = pix.scaled(200, 140, Qt.KeepAspectRatio, Qt.SmoothTransformation)
#                     thumb_label.setPixmap(thumb)
#                 except Exception:
#                     placeholder = QPixmap(200, 140)
#                     placeholder.fill(QColor("#e5e7eb"))
#                     thumb_label.setPixmap(placeholder)
#                 name_label = QLabel(r.get('title', 'Stock Image'))

#             name_label.setWordWrap(True)
#             name_label.setStyleSheet("font-weight: 600; font-size: 12px;")

#             sim_label = QLabel(f"{r.get('score', 0)}% match")
#             sim_label.setStyleSheet("color: #6b7280; font-size: 12px;")

#             l.addWidget(thumb_label)
#             l.addWidget(name_label)
#             l.addWidget(sim_label)
#             l.addStretch()
#             self.results_layout.addWidget(card)

#         self.results_layout.addStretch()
#         self.results_card.show()
#         # make sure we scroll to results (UI friendly)
#         self.results_scroll.ensureVisible(0, 0)

#     def perform_stock_search(self):
#         query = self.search_input.text().strip()
#         if not query:
#             QMessageBox.warning(self, "Input Error", "Please enter a search query.")
#             return

#         results = search_shutterstock_mock(query, per_page=9)
#         data = results.get('data', [])

#         # Clear previous grid
#         for i in reversed(range(self.stock_grid.count())):
#             w = self.stock_grid.itemAt(i).widget()
#             if w:
#                 w.deleteLater()

#         # Add new results in grid 3 columns
#         cols = 3
#         for idx, item in enumerate(data):
#             rcard = ModernCard()
#             rcard.setFixedSize(320, 300)
#             rl = QVBoxLayout(rcard)
#             rl.setContentsMargins(8, 8, 8, 8)
#             rl.setSpacing(6)

#             # image
#             img_label = QLabel()
#             img_label.setFixedHeight(160)
#             img_label.setAlignment(Qt.AlignCenter)
#             url = item['assets']['preview']['url']
#             try:
#                 resp = requests.get(url, timeout=6)
#                 resp.raise_for_status()
#                 qimg = QImage.fromData(resp.content)
#                 pix = QPixmap.fromImage(qimg)
#                 img_label.setPixmap(pix.scaled(300, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation))
#             except Exception:
#                 tmp = QPixmap(300, 160)
#                 tmp.fill(QColor("#f3f4f6"))
#                 img_label.setPixmap(tmp)

#             title = QLabel(item['title'])
#             title.setWordWrap(True)
#             title.setStyleSheet("font-weight: 600; font-size: 13px;")
#             dims = QLabel(item.get('dimensions', ''))
#             dims.setStyleSheet("color: #6b7280; font-size: 12px;")

#             btn_row = QHBoxLayout()
#             preview_btn = ModernButton("👁️")
#             preview_btn.setFixedSize(40, 32)
#             download_btn = ModernButton("⬇️", primary=True)
#             download_btn.setFixedSize(40, 32)
#             btn_row.addWidget(preview_btn)
#             btn_row.addWidget(download_btn)
#             btn_row.addStretch()

#             rl.addWidget(img_label)
#             rl.addWidget(title)
#             rl.addWidget(dims)
#             rl.addLayout(btn_row)

#             row = idx // cols
#             col = idx % cols
#             self.stock_grid.addWidget(rcard, row, col)

#         self.stock_results_card.show()


# # ----------------------
# # Main
# # ----------------------
# def main():
#     app = QApplication(sys.argv)
#     app.setStyle('Fusion')

#     palette = QPalette()
#     palette.setColor(QPalette.Window, QColor(248, 250, 252))
#     palette.setColor(QPalette.WindowText, QColor(17, 24, 39))
#     app.setPalette(palette)

#     w = ImageManager()
#     w.show()
#     sys.exit(app.exec_())


# if __name__ == "__main__":
#     main()
import sys
import requests
from io import BytesIO
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QScrollArea, QFrame, QSizePolicy
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt

# 🔑 Shutterstock API credentials
CLIENT_ID = "1qvtNV3tIMx8ZsGKpF18gAAETjIE7gAG"
CLIENT_SECRET = "lh31fwva3wLnLdkB"

class ImageHub(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ImageHub - Professional Image Discovery")
        self.setGeometry(100, 100, 1200, 700)
        self.setStyleSheet("background-color: #f7f9fc;")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)

        # Sidebar
        sidebar = self.create_sidebar()
        layout.addWidget(sidebar, 1)

        # Main Content
        self.main_content = self.create_main_content()
        layout.addWidget(self.main_content, 4)

    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setStyleSheet("background-color: #0d1b2a; color: white;")
        vbox = QVBoxLayout(sidebar)
        vbox.setContentsMargins(20, 30, 20, 20)
        vbox.setSpacing(20)

        title = QLabel("ImageHub")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setStyleSheet("color: white;")
        vbox.addWidget(title)

        subtitle = QLabel("Discover & Match Images")
        subtitle.setStyleSheet("color: #9fb4c7; font-size: 12px;")
        vbox.addWidget(subtitle)

        vbox.addSpacing(40)

        find_btn = QLabel("Find Similar Images\nSearch local database")
        find_btn.setStyleSheet("color: white; font-size: 13px;")
        vbox.addWidget(find_btn)

        stock_btn = QPushButton("Stock Images\nBrowse Shutterstock")
        stock_btn.setStyleSheet("""
            QPushButton {
                background-color: #4e54c8;
                color: white;
                font-weight: bold;
                padding: 12px;
                border-radius: 10px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #3b40a0;
            }
        """)
        vbox.addWidget(stock_btn)

        vbox.addStretch()
        footer = QLabel("Professional Image Discovery")
        footer.setStyleSheet("color: #9fb4c7; font-size: 11px;")
        vbox.addWidget(footer, alignment=Qt.AlignBottom)

        return sidebar

    def create_main_content(self):
        main = QFrame()
        vbox = QVBoxLayout(main)
        vbox.setContentsMargins(30, 30, 30, 30)
        vbox.setSpacing(20)

        # Title
        title = QLabel("Stock Image Search")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        vbox.addWidget(title)

        subtitle = QLabel("Discover professional stock images (Shutterstock)")
        subtitle.setStyleSheet("color: #6c757d; font-size: 13px;")
        vbox.addWidget(subtitle)

        # Search bar
        search_box = QHBoxLayout()
        self.query_input = QLineEdit()
        self.query_input.setPlaceholderText("Search Shutterstock images...")
        self.query_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 10px;
                font-size: 14px;
            }
        """)
        search_box.addWidget(self.query_input)

        search_btn = QPushButton("🔍 Search")
        search_btn.setStyleSheet("""
            QPushButton {
                background-color: qlineargradient(
                    spread:pad, x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4e54c8, stop:1 #8f94fb
                );
                color: white;
                font-weight: bold;
                padding: 10px 20px;
                border-radius: 10px;
            }
            QPushButton:hover { background-color: #3b40a0; }
        """)
        search_btn.clicked.connect(self.perform_search)
        search_box.addWidget(search_btn)

        vbox.addLayout(search_box)

        # Scrollable results area
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.results_widget = QWidget()
        self.results_layout = QHBoxLayout(self.results_widget)
        self.results_layout.setSpacing(15)
        self.results_layout.setContentsMargins(10,10,10,10)
        self.scroll_area.setWidget(self.results_widget)
        vbox.addWidget(self.scroll_area)

        return main

    def search_shutterstock(self, query, per_page=8):
        url = "https://api.shutterstock.com/v2/images/search"
        params = {"query": query, "per_page": per_page}
        resp = requests.get(url, params=params, auth=(CLIENT_ID, CLIENT_SECRET))
        resp.raise_for_status()
        return resp.json()

    def perform_search(self):
        query = self.query_input.text().strip()
        if not query:
            return

        # Clear old results
        for i in reversed(range(self.results_layout.count())):
            widget = self.results_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        try:
            results = self.search_shutterstock(query)
        except Exception as e:
            error_lbl = QLabel(f"Error: {e}")
            self.results_layout.addWidget(error_lbl)
            return

        if not results.get("data"):
            self.results_layout.addWidget(QLabel("No results found"))
            return

        for item in results["data"]:
            img_url = item["assets"]["preview"]["url"]
            try:
                img_resp = requests.get(img_url)
                pixmap = QPixmap()
                pixmap.loadFromData(img_resp.content)
                pixmap = pixmap.scaled(200, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)

                card = QFrame()
                card.setStyleSheet("""
                    QFrame {
                        background: white;
                        border-radius: 12px;
                        border: 1px solid #ddd;
                    }
                """)
                card.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
                card_layout = QVBoxLayout(card)
                card_layout.setContentsMargins(10,10,10,10)

                img_label = QLabel()
                img_label.setPixmap(pixmap)
                card_layout.addWidget(img_label)

                title = QLabel(f"ID: {item['id']}")
                title.setStyleSheet("font-weight: bold; font-size: 13px;")
                card_layout.addWidget(title)

                size_lbl = QLabel(f"{item['assets']['preview']['width']}×{item['assets']['preview']['height']}")
                size_lbl.setStyleSheet("color: #555; font-size: 12px;")
                card_layout.addWidget(size_lbl)

                self.results_layout.addWidget(card)

            except Exception as e:
                print("Failed to load image:", e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = ImageHub()
    win.show()
    sys.exit(app.exec_())
