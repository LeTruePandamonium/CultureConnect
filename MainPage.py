import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageTk
import os
import subprocess
import sys

# Initialize main window
root = tk.Tk()
root.title("CultureConnect")

# Load custom font
try:
    custom_font_path = "C:\\Users\\visp\\Downloads\\CultureConnect\\LeagueSpartan-Bold.otf"
    
    title_font = tkfont.Font(family="League Spartan", size=28, weight="bold")
    button_font = tkfont.Font(family="League Spartan", size=12, weight="bold")
    label_font = tkfont.Font(family="League Spartan", size=12, weight="bold")
except:
    # Fallback to Helvetica if custom font fails to load
    title_font = ("Helvetica", 28, "bold")
    button_font = ("Helvetica", 12, "bold")
    label_font = ("Helvetica", 12, "bold")


screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f"{screen_width}x{screen_height}")


resized_images = {}

def resize_image(image_path, width, height):
    """Resize image and store in cache to avoid reloading"""
    key = f"{image_path}_{width}_{height}"
    if key not in resized_images:
        bg_image = Image.open(image_path)
        resized_images[key] = ImageTk.PhotoImage(bg_image.resize((width, height), Image.Resampling.LANCZOS))
    return resized_images[key]

def update_background(canvas, image_path):
    """Update the background image when window is resized"""
    width = canvas.winfo_width()
    height = canvas.winfo_height()
    if width > 1 and height > 1:  # Ensure window is visible
        bg_photo = resize_image(image_path, width, height)
        canvas.itemconfig("background", image=bg_photo)

class DynamicFrame(tk.Frame):
    """Base class for all frames with dynamic resizing"""
    def __init__(self, parent, bg_image_path):
        super().__init__(parent)
        self.bg_image_path = bg_image_path
        
        # Create canvas for background
        self.canvas = tk.Canvas(self)
        self.canvas.pack(fill="both", expand=True)
        
        # Initial background setup
        self.update_background()
        
        # Bind resize event
        self.canvas.bind("<Configure>", lambda e: self.update_background())
    
    def update_background(self):
        """Update background image on resize"""
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if width > 1 and height > 1:  # Ensure window is visible
            bg_photo = resize_image(self.bg_image_path, width, height)
            if not hasattr(self, 'bg_item'):
                self.bg_item = self.canvas.create_image(0, 0, image=bg_photo, anchor="nw", tags="background")
            else:
                self.canvas.itemconfig(self.bg_item, image=bg_photo)


frame_container = tk.Frame(root)
frame_container.pack(fill="both", expand=True)


def show_frame(frame_class):
    for widget in frame_container.winfo_children():
        widget.destroy()  
    frame = frame_class(frame_container)
    frame.pack(fill="both", expand=True)

class MainPage(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image
        
        # Set canvas background color
        self.canvas.configure(bg="#6096ba")
        
        # Logo placeholder
        logo_img = tk.PhotoImage(file="logo.png")  # Placeholder for logo image
        resized_logo = logo_img.subsample(1, 1)  # Resize the image (adjusted for larger size)
        self.logo_label = tk.Label(self.canvas, image=resized_logo, bg="#6096ba")
        self.logo_label.image = resized_logo  # Keep a reference to avoid garbage collection
        self.logo_label.place(relx=0.5, rely=0.3, anchor="center")  # Adjusted position (moved down)

        # Title
        self.title = tk.Label(self.canvas, text="CultureConnect", font=("League Spartan", 50, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.50, anchor="center")  # Adjusted position (moved down)

        # Buttons
        button_bg = "#8abee6"
        button_fg = "#35495e"
        button_width = 20

        self.start_btn = tk.Button(self.canvas, text="START", font=button_font, bg=button_bg, fg=button_fg, width=button_width,
                              command=lambda: show_frame(ChooseLangPage))
        self.start_btn.place(relx=0.5, rely=0.6, anchor="center")  # Adjusted position (moved down)

        self.about_btn = tk.Button(self.canvas, text="ABOUT US", font=button_font, bg=button_bg, fg=button_fg, width=button_width,
                              command=lambda: show_frame(AboutUs))
        self.about_btn.place(relx=0.5, rely=0.7, anchor="center")  # Adjusted position (moved down)

        # Key bindings for MainPage
        root.bind("1", lambda event: self.start_btn.invoke())  # Press "1" for START
        root.bind("2", lambda event: self.about_btn.invoke())  # Press "2" for ABOUT US

class AboutUs(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image

        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="About Us", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")  # Centered at the top

        # Description text
        description_text = (
            "Connecting with different cultures for a better future.\n\n"
            "We believe that language should never be a barrier to understanding and connection.\n\n"
            "We are a small group of students from STI College Pasay-EDSA, driven by a shared passion for learning languages—"
            "especially Japanese, Chinese, and Korean. Inspired by our curiosity and love for culture, we created a hardware device "
            "designed to translate these languages into our native tongue, Filipino.\n\n"
            "Our goal is to make language learning more accessible, engaging, and meaningful. This device represents more than just "
            "a thesis project—it’s a step toward bridging cultural gaps and empowering others to explore the world through language."
        )

        self.description = tk.Label(self.canvas, text=description_text, font=("League Spartan", 20), fg="white", bg="#6096ba", justify="center", wraplength=800)
        self.description.place(relx=0.5, rely=0.5, anchor="center")  # Centered in the middle

        # Back button
        self.back_button = tk.Button(self.canvas, 
                                     text="BACK", 
                                     font=("League Spartan", 16, "bold"), 
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(MainPage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Bottom-left corner

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back
        
class ChooseLangPage(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image
        
        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Choose a Language", font=title_font, fg="black", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Load flag images
        flag_size = (250, 150)
        self.japan_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "japan_flag.png")).resize(flag_size))
        self.korea_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "korea_flag.png")).resize(flag_size))
        self.china_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "china_flag.png")).resize(flag_size))

        # Flag buttons
        self.japan_btn = tk.Button(self.canvas, image=self.japan_flag, bd=0, bg="#6096ba",
                                   command=lambda: show_frame(JapModePage))
        self.japan_btn.place(relx=0.2, rely=0.4, anchor="center")

        self.korea_btn = tk.Button(self.canvas, image=self.korea_flag, bd=0, bg="#6096ba",
                                   command=lambda: show_frame(KorModePage))
        self.korea_btn.place(relx=0.5, rely=0.4, anchor="center")

        self.china_btn = tk.Button(self.canvas, image=self.china_flag, bd=0, bg="#6096ba",
                                   command=lambda: show_frame(ChiModePage))
        self.china_btn.place(relx=0.8, rely=0.4, anchor="center")

        # Labels under flags with no background color
        self.japan_lbl = tk.Label(self.canvas, text="1. Japan", font=label_font, fg="black", bg="#6096ba")
        self.japan_lbl.place(relx=0.2, rely=0.575, anchor="center")

        self.korea_lbl = tk.Label(self.canvas, text="2. Korea", font=label_font, fg="black", bg="#6096ba")
        self.korea_lbl.place(relx=0.5, rely=0.575, anchor="center")

        self.china_lbl = tk.Label(self.canvas, text="3. China", font=label_font, fg="black", bg="#6096ba")
        self.china_lbl.place(relx=0.8, rely=0.575, anchor="center")

        # Back button
        self.back_btn = tk.Button(self.canvas, text="BACK", font=button_font, bg="white", fg="black", bd=2,
                                  command=lambda: show_frame(MainPage))
        self.back_btn.place(relx=0.5, rely=0.7, anchor="center")

        # Key bindings for ChooseLangPage
        root.bind("1", lambda event: self.japan_btn.invoke())  # Press "1" for Japanese
        root.bind("2", lambda event: self.korea_btn.invoke())  # Press "2" for Korean
        root.bind("3", lambda event: self.china_btn.invoke())  # Press "3" for Chinese
        root.bind("4", lambda event: self.back_btn.invoke())   # Press "4" for Back

class JapModePage(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # === TITLE SECTION ===
        self.title_canvas = tk.Canvas(self.canvas, bg="#6096ba", highlightthickness=0)
        self.title_canvas.place(relx=0.5, rely=0.1, anchor="center", width=450, height=100)

        self.title_canvas.create_text(40, 50, text="JAP", font=("League Spartan", 48, "bold"), fill="white", anchor="w")
        self.title_canvas.create_text(160, 50, text="AN", font=("League Spartan", 48, "bold"), fill="red", anchor="w")
        self.title_canvas.create_text(260, 50, text="ESE", font=("League Spartan", 48, "bold"), fill="white", anchor="w")

        flag_size = (80, 50)
        self.japan_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "japan_flag.png")).resize(flag_size, Image.Resampling.LANCZOS))
        self.flag_label = tk.Label(self.canvas, image=self.japan_flag, bg="#6096ba")
        self.flag_label.place(relx=0.37, rely=0.1, anchor="center")

        # === BUTTON SECTION ===
        icon_size = (150, 150)
        self.translate_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "translate_icon.png")).resize(icon_size))
        self.tutoring_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "tutoring_icon.png")).resize(icon_size))
        self.drills_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "drills_icon.png")).resize(icon_size))

        frame_size = icon_size[0] + 4

        self.translate_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.translate_frame.place(relx=0.3, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.translate_button = tk.Button(self.translate_frame, image=self.translate_icon, bd=0, bg="#6096ba", command=lambda: show_frame(JapTranslate))
        self.translate_button.pack()

        self.tutoring_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.tutoring_frame.place(relx=0.5, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.tutoring_button = tk.Button(self.tutoring_frame, image=self.tutoring_icon, bd=0, bg="#6096ba", command=lambda: show_frame(JapTutoring))
        self.tutoring_button.pack()

        self.drills_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.drills_frame.place(relx=0.7, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.drills_button = tk.Button(self.drills_frame, image=self.drills_icon, bd=0, bg="#6096ba", command=lambda: show_frame(JapDrills))
        self.drills_button.pack()

        # === LABEL SECTION ===
        self.translate_label = tk.Label(self.canvas, text="1. TRANSLATE", font=label_font, fg="black", bg="#6096ba")
        self.translate_label.place(relx=0.3, rely=0.65, anchor="center")

        self.tutoring_label = tk.Label(self.canvas, text="2. TUTORING", font=label_font, fg="black", bg="#6096ba")
        self.tutoring_label.place(relx=0.5, rely=0.65, anchor="center")

        self.drills_label = tk.Label(self.canvas, text="3. DRILLS", font=label_font, fg="black", bg="#6096ba")
        self.drills_label.place(relx=0.7, rely=0.65, anchor="center")

        # === BACK BUTTON SECTION ===
        self.back_button = tk.Button(self.canvas, text="BACK", font=button_font, bg="white", fg="black", bd=2, command=lambda: show_frame(ChooseLangPage))
        self.back_button.place(relx=0.5, rely=0.8, anchor="center")

        # === KEY BINDINGS ===
        root.bind("1", lambda event: self.translate_button.invoke())
        root.bind("2", lambda event: self.tutoring_button.invoke())
        root.bind("3", lambda event: self.drills_button.invoke())
        root.bind("4", lambda event: self.back_button.invoke())

class JapTranslate(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Translate", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")  # Align to the left

        # Translation box with black border
        self.translation_frame = tk.Frame(self.canvas, 
                                          bg="#8abee6", 
                                          highlightthickness=2, 
                                          highlightbackground="black")
        self.translation_frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)

        # Placeholder text inside the translation box
        self.placeholder_label = tk.Label(self.translation_frame, text="Speak", font=("League Spartan", 16), fg="white", bg="#8abee6")
        self.placeholder_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back button
        self.back_button = tk.Button(self.canvas, 
                                     text="BACK", 
                                     font=("League Spartan", 16, "bold"), 
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapTutoring(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Tutoring", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")  # Centered at the top

        # Button callbacks
        def open_colors():
            show_frame(JapColors)

        def open_animals():
            show_frame(JapAnimals)

        def open_shapes():
            show_frame(JapShapes)

        def open_numbers():
            show_frame(JapNumbers)

        def open_jap_alphabet():
            show_frame(JapAlphabet)

        # Load button icons
        icon_size = (150, 150)
        self.colors_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "colors_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.animals_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "animals_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.shapes_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "shapes_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.numbers_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "numbers_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.jap_alphabet_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "japalphabet_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))

        # Frame border settings
        border_width = 2
        frame_size = icon_size[0] + border_width * 2

        # Colors button with frame
        self.colors_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.colors_frame.place(relx=0.2, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.colors_button = tk.Button(self.colors_frame, image=self.colors_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_colors)
        self.colors_button.pack()

        # Animals button with frame
        self.animals_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.animals_frame.place(relx=0.4, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.animals_button = tk.Button(self.animals_frame, image=self.animals_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_animals)
        self.animals_button.pack()

        # Shapes button with frame
        self.shapes_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.shapes_frame.place(relx=0.6, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.shapes_button = tk.Button(self.shapes_frame, image=self.shapes_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_shapes)
        self.shapes_button.pack()

        # Numbers button with frame
        self.numbers_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.numbers_frame.place(relx=0.8, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.numbers_button = tk.Button(self.numbers_frame, image=self.numbers_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_numbers)
        self.numbers_button.pack()

        # Japanese Alphabet button with frame
        self.jap_alphabet_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.jap_alphabet_frame.place(relx=0.5, rely=0.7, anchor="center", width=frame_size, height=frame_size)
        self.jap_alphabet_button = tk.Button(self.jap_alphabet_frame, image=self.jap_alphabet_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_jap_alphabet)
        self.jap_alphabet_button.pack()

        # Labels
        self.colors_label = tk.Label(self.canvas, text="1. Colors", font=label_font, fg="white", bg="#6096ba")
        self.colors_label.place(relx=0.2, rely=0.5, anchor="center")

        self.animals_label = tk.Label(self.canvas, text="2. Animals", font=label_font, fg="white", bg="#6096ba")
        self.animals_label.place(relx=0.4, rely=0.5, anchor="center")

        self.shapes_label = tk.Label(self.canvas, text="3. Shapes", font=label_font, fg="white", bg="#6096ba")
        self.shapes_label.place(relx=0.6, rely=0.5, anchor="center")

        self.numbers_label = tk.Label(self.canvas, text="4. Numbers", font=label_font, fg="white", bg="#6096ba")
        self.numbers_label.place(relx=0.8, rely=0.5, anchor="center")

        self.jap_alphabet_label = tk.Label(self.canvas, text="5. Japanese Alphabet", font=label_font, fg="white", bg="#6096ba")
        self.jap_alphabet_label.place(relx=0.5, rely=0.8, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2, command=lambda: show_frame(JapModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key bindings for navigation
        root.bind("1", lambda event: open_colors())         # Press "1" for Colors
        root.bind("2", lambda event: open_animals())        # Press "2" for Animals
        root.bind("3", lambda event: open_shapes())         # Press "3" for Shapes
        root.bind("4", lambda event: open_numbers())        # Press "4" for Numbers
        root.bind("5", lambda event: open_jap_alphabet())   # Press "5" for Japanese Alphabet
        root.bind("6", lambda event: self.back_button.invoke())  # Press "6" for Back to JapModePage

class JapColors(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Colors", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapAnimals(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Animals", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapShapes(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Shapes", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapNumbers(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Numbers", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapAlphabet(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Japanese Alphabet", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class JapDrills(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Drills", font=("League Spartan", 48, "bold"),
                              fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")

        # New Buttons
        self.words_button = tk.Button(self.canvas, text="Words", font=button_font,
                                      bg="white", fg="black", bd=2)
        self.words_button.place(relx=0.4, rely=0.25, anchor="center")

        self.phrases_button = tk.Button(self.canvas, text="Phrases", font=button_font,
                                        bg="white", fg="black", bd=2)
        self.phrases_button.place(relx=0.6, rely=0.25, anchor="center")

        # Left Box
        self.speak_frame = tk.Frame(self.canvas, bg="#8abee6",
                                    highlightthickness=2, highlightbackground="black")
        self.speak_frame.place(relx=0.3, rely=0.5, anchor="center", width=300, height=300)

        self.speak_label = tk.Label(self.speak_frame, text="Speak", font=("League Spartan", 16),
                                    fg="white", bg="#8abee6")
        self.speak_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Right Box
        self.translated_frame = tk.Frame(self.canvas, bg="#8abee6",
                                         highlightthickness=2, highlightbackground="black")
        self.translated_frame.place(relx=0.7, rely=0.5, anchor="center", width=300, height=300)

        self.translated_label = tk.Label(self.translated_frame, text="Translated", font=("League Spartan", 16),
                                         fg="white", bg="#8abee6")
        self.translated_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back Button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(JapModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        root.bind("1", lambda event: self.back_button.invoke())




class KorModePage(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # === TITLE SECTION ===
        self.title_canvas = tk.Canvas(self.canvas, bg="#6096ba", highlightthickness=0)
        self.title_canvas.place(relx=0.5, rely=0.1, anchor="center", width=450, height=100)

        self.title_canvas.create_text(40, 50, text="KO", font=("League Spartan", 48, "bold"), fill="red", anchor="w")
        self.title_canvas.create_text(148, 50, text="RE", font=("League Spartan", 48, "bold"), fill="white", anchor="w")
        self.title_canvas.create_text(235, 50, text="AN", font=("League Spartan", 48, "bold"), fill="blue", anchor="w")

        flag_size = (80, 50)
        self.korea_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "korea_flag.png")).resize(flag_size, Image.Resampling.LANCZOS))
        self.flag_label = tk.Label(self.canvas, image=self.korea_flag, bg="#6096ba")
        self.flag_label.place(relx=0.37, rely=0.1, anchor="center")

        # === BUTTON SECTION ===
        icon_size = (150, 150)
        self.translate_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "translate_icon.png")).resize(icon_size))
        self.tutoring_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "tutoring_icon.png")).resize(icon_size))
        self.drills_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "drills_icon.png")).resize(icon_size))

        frame_size = icon_size[0] + 4

        self.translate_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.translate_frame.place(relx=0.3, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.translate_button = tk.Button(self.translate_frame, image=self.translate_icon, bd=0, bg="#6096ba", command=lambda: show_frame(KorTranslate))
        self.translate_button.pack()

        self.tutoring_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.tutoring_frame.place(relx=0.5, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.tutoring_button = tk.Button(self.tutoring_frame, image=self.tutoring_icon, bd=0, bg="#6096ba", command=lambda: show_frame(KorTutoring))
        self.tutoring_button.pack()

        self.drills_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.drills_frame.place(relx=0.7, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.drills_button = tk.Button(self.drills_frame, image=self.drills_icon, bd=0, bg="#6096ba", command=lambda: show_frame(KorDrills))
        self.drills_button.pack()

        # === LABEL SECTION ===
        self.translate_label = tk.Label(self.canvas, text="1. TRANSLATE", font=label_font, fg="black", bg="#6096ba")
        self.translate_label.place(relx=0.3, rely=0.65, anchor="center")

        self.tutoring_label = tk.Label(self.canvas, text="2. TUTORING", font=label_font, fg="black", bg="#6096ba")
        self.tutoring_label.place(relx=0.5, rely=0.65, anchor="center")

        self.drills_label = tk.Label(self.canvas, text="3. DRILLS", font=label_font, fg="black", bg="#6096ba")
        self.drills_label.place(relx=0.7, rely=0.65, anchor="center")

        # === BACK BUTTON SECTION ===
        self.back_button = tk.Button(self.canvas, text="BACK", font=button_font, bg="white", fg="black", bd=2, command=lambda: show_frame(ChooseLangPage))
        self.back_button.place(relx=0.5, rely=0.8, anchor="center")

        # === KEY BINDINGS ===
        root.bind("1", lambda event: self.translate_button.invoke())
        root.bind("2", lambda event: self.tutoring_button.invoke())
        root.bind("3", lambda event: self.drills_button.invoke())
        root.bind("4", lambda event: self.back_button.invoke())

class KorTranslate(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image
        
        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Translate", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")  # Align to the top-left

        # Translation box with black border
        self.translation_frame = tk.Frame(self.canvas, 
                                          bg="#8abee6", 
                                          highlightthickness=2, 
                                          highlightbackground="black")
        self.translation_frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)

        # Placeholder text inside the translation box
        self.placeholder_label = tk.Label(self.translation_frame, text="Speak", font=("League Spartan", 16), fg="white", bg="#8abee6")
        self.placeholder_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back button
        self.back_button = tk.Button(self.canvas, 
                                     text="BACK", 
                                     font=("League Spartan", 16, "bold"), 
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorTutoring(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image

        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Tutoring", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")  # Centered at the top

        # Button callbacks
        def open_colors():
            show_frame(KorColors)

        def open_animals():
            show_frame(KorAnimals)

        def open_shapes():
            show_frame(KorShapes)

        def open_numbers():
            show_frame(KorNumbers)

        def open_kor_alphabet():
            show_frame(KorAlphabet)

        # Load button icons
        icon_size = (150, 150)
        self.colors_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "colors_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.animals_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "animals_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.shapes_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "shapes_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.numbers_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "numbers_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.kor_alphabet_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "koralphabet_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))

        # Frame border settings
        border_width = 2
        frame_size = icon_size[0] + border_width * 2

        # Colors button with frame
        self.colors_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.colors_frame.place(relx=0.2, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.colors_button = tk.Button(self.colors_frame, image=self.colors_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_colors)
        self.colors_button.pack()

        # Animals button with frame
        self.animals_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.animals_frame.place(relx=0.4, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.animals_button = tk.Button(self.animals_frame, image=self.animals_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_animals)
        self.animals_button.pack()

        # Shapes button with frame
        self.shapes_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.shapes_frame.place(relx=0.6, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.shapes_button = tk.Button(self.shapes_frame, image=self.shapes_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_shapes)
        self.shapes_button.pack()

        # Numbers button with frame
        self.numbers_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.numbers_frame.place(relx=0.8, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.numbers_button = tk.Button(self.numbers_frame, image=self.numbers_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_numbers)
        self.numbers_button.pack()

        # Korean Alphabet button with frame
        self.kor_alphabet_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.kor_alphabet_frame.place(relx=0.5, rely=0.7, anchor="center", width=frame_size, height=frame_size)
        self.kor_alphabet_button = tk.Button(self.kor_alphabet_frame, image=self.kor_alphabet_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_kor_alphabet)
        self.kor_alphabet_button.pack()

        # Labels
        self.colors_label = tk.Label(self.canvas, text="1. Colors", font=label_font, fg="white", bg="#6096ba")
        self.colors_label.place(relx=0.2, rely=0.5, anchor="center")

        self.animals_label = tk.Label(self.canvas, text="2. Animals", font=label_font, fg="white", bg="#6096ba")
        self.animals_label.place(relx=0.4, rely=0.5, anchor="center")

        self.shapes_label = tk.Label(self.canvas, text="3. Shapes", font=label_font, fg="white", bg="#6096ba")
        self.shapes_label.place(relx=0.6, rely=0.5, anchor="center")

        self.numbers_label = tk.Label(self.canvas, text="4. Numbers", font=label_font, fg="white", bg="#6096ba")
        self.numbers_label.place(relx=0.8, rely=0.5, anchor="center")

        self.kor_alphabet_label = tk.Label(self.canvas, text="5. Korean Alphabet", font=label_font, fg="white", bg="#6096ba")
        self.kor_alphabet_label.place(relx=0.5, rely=0.8, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2, command=lambda: show_frame(KorModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key bindings for navigation
        root.bind("1", lambda event: open_colors())         # Press "1" for Colors
        root.bind("2", lambda event: open_animals())        # Press "2" for Animals
        root.bind("3", lambda event: open_shapes())         # Press "3" for Shapes
        root.bind("4", lambda event: open_numbers())        # Press "4" for Numbers
        root.bind("5", lambda event: open_kor_alphabet())   # Press "5" for Korean Alphabet
        root.bind("6", lambda event: self.back_button.invoke())  # Press "6" for Back to KorModePage

class KorColors(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Colors", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorAnimals(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Animals", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorShapes(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Shapes", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorNumbers(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Numbers", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorAlphabet(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Korean Alphabet", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class KorDrills(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Drills", font=("League Spartan", 48, "bold"),
                              fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")

        # New Buttons
        self.words_button = tk.Button(self.canvas, text="Words", font=button_font,
                                      bg="white", fg="black", bd=2)
        self.words_button.place(relx=0.4, rely=0.25, anchor="center")

        self.phrases_button = tk.Button(self.canvas, text="Phrases", font=button_font,
                                        bg="white", fg="black", bd=2)
        self.phrases_button.place(relx=0.6, rely=0.25, anchor="center")

        # Left box for "Speak"
        self.speak_frame = tk.Frame(self.canvas, bg="#8abee6",
                                    highlightthickness=2, highlightbackground="black")
        self.speak_frame.place(relx=0.3, rely=0.5, anchor="center", width=300, height=300)

        self.speak_label = tk.Label(self.speak_frame, text="Speak", font=("League Spartan", 16),
                                    fg="white", bg="#8abee6")
        self.speak_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Right box for "Translated"
        self.translated_frame = tk.Frame(self.canvas, bg="#8abee6",
                                         highlightthickness=2, highlightbackground="black")
        self.translated_frame.place(relx=0.7, rely=0.5, anchor="center", width=300, height=300)

        self.translated_label = tk.Label(self.translated_frame, text="Translated", font=("League Spartan", 16),
                                         fg="white", bg="#8abee6")
        self.translated_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(KorModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        root.bind("1", lambda event: self.back_button.invoke())




class ChiModePage(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        # === TITLE SECTION ===
        self.title_canvas = tk.Canvas(self.canvas, bg="#6096ba", highlightthickness=0)
        self.title_canvas.place(relx=0.5, rely=0.1, anchor="center", width=450, height=100)

        self.title_canvas.create_text(40, 50, text="C", font=("League Spartan", 48, "bold"), fill="yellow", anchor="w")
        self.title_canvas.create_text(85, 50, text="HINESE", font=("League Spartan", 48, "bold"), fill="red", anchor="w")

        flag_size = (80, 50)
        self.china_flag = ImageTk.PhotoImage(Image.open(os.path.join("flags", "china_flag.png")).resize(flag_size, Image.Resampling.LANCZOS))
        self.flag_label = tk.Label(self.canvas, image=self.china_flag, bg="#6096ba")
        self.flag_label.place(relx=0.37, rely=0.1, anchor="center")

        # === BUTTON SECTION ===
        icon_size = (150, 150)
        self.translate_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "translate_icon.png")).resize(icon_size))
        self.tutoring_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "tutoring_icon.png")).resize(icon_size))
        self.drills_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "drills_icon.png")).resize(icon_size))

        frame_size = icon_size[0] + 4

        self.translate_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.translate_frame.place(relx=0.3, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.translate_button = tk.Button(self.translate_frame, image=self.translate_icon, bd=0, bg="#6096ba", command=lambda: show_frame(ChiTranslate))
        self.translate_button.pack()

        self.tutoring_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.tutoring_frame.place(relx=0.5, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.tutoring_button = tk.Button(self.tutoring_frame, image=self.tutoring_icon, bd=0, bg="#6096ba", command=lambda: show_frame(ChiTutoring))
        self.tutoring_button.pack()

        self.drills_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=2, highlightbackground="black")
        self.drills_frame.place(relx=0.7, rely=0.5, anchor="center", width=frame_size, height=frame_size)
        self.drills_button = tk.Button(self.drills_frame, image=self.drills_icon, bd=0, bg="#6096ba", command=lambda: show_frame(ChiDrills))
        self.drills_button.pack()

        # === LABEL SECTION ===
        self.translate_label = tk.Label(self.canvas, text="1. TRANSLATE", font=label_font, fg="black", bg="#6096ba")
        self.translate_label.place(relx=0.3, rely=0.65, anchor="center")

        self.tutoring_label = tk.Label(self.canvas, text="2. TUTORING", font=label_font, fg="black", bg="#6096ba")
        self.tutoring_label.place(relx=0.5, rely=0.65, anchor="center")

        self.drills_label = tk.Label(self.canvas, text="3. DRILLS", font=label_font, fg="black", bg="#6096ba")
        self.drills_label.place(relx=0.7, rely=0.65, anchor="center")

        # === BACK BUTTON SECTION ===
        self.back_button = tk.Button(self.canvas, text="BACK", font=button_font, bg="white", fg="black", bd=2, command=lambda: show_frame(ChooseLangPage))
        self.back_button.place(relx=0.5, rely=0.8, anchor="center")

        # === KEY BINDINGS ===
        root.bind("1", lambda event: self.translate_button.invoke())
        root.bind("2", lambda event: self.tutoring_button.invoke())
        root.bind("3", lambda event: self.drills_button.invoke())
        root.bind("4", lambda event: self.back_button.invoke())

class ChiTranslate(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image

        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Translate", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")  # Align to the top-left

        # Translation box with black border
        self.translation_frame = tk.Frame(self.canvas, 
                                          bg="#8abee6", 
                                          highlightthickness=2, 
                                          highlightbackground="black")
        self.translation_frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)

        # Placeholder text inside the translation box
        self.placeholder_label = tk.Label(self.translation_frame, text="Speak", font=("League Spartan", 16), fg="white", bg="#8abee6")
        self.placeholder_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back button
        self.back_button = tk.Button(self.canvas, 
                                     text="BACK", 
                                     font=("League Spartan", 16, "bold"), 
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key binding for back button
        root.bind("1", lambda event: self.back_button.invoke())  # Press "1" for Back

class ChiTutoring(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image

        # Set canvas background color
        self.canvas.configure(bg="#6096ba")

        # Title with no background and white text color
        self.title = tk.Label(self.canvas, text="Tutoring", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")  # Centered at the top

        # Button callbacks
        def open_colors():
            show_frame(ChiColors)

        def open_animals():
            show_frame(ChiAnimals)

        def open_shapes():
            show_frame(ChiShapes)

        def open_numbers():
            show_frame(ChiNumbers)

        def open_chi_alphabet():
            show_frame(ChiAlphabet)

        # Load button icons
        icon_size = (150, 150)
        self.colors_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "colors_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.animals_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "animals_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.shapes_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "shapes_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.numbers_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "numbers_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))
        self.chi_alphabet_icon = ImageTk.PhotoImage(Image.open(os.path.join("icons", "chialphabet_icon.png")).resize(icon_size, Image.Resampling.LANCZOS))

        # Frame border settings
        border_width = 2
        frame_size = icon_size[0] + border_width * 2

        # Colors button with frame
        self.colors_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.colors_frame.place(relx=0.2, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.colors_button = tk.Button(self.colors_frame, image=self.colors_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_colors)
        self.colors_button.pack()

        # Animals button with frame
        self.animals_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.animals_frame.place(relx=0.4, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.animals_button = tk.Button(self.animals_frame, image=self.animals_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_animals)
        self.animals_button.pack()

        # Shapes button with frame
        self.shapes_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.shapes_frame.place(relx=0.6, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.shapes_button = tk.Button(self.shapes_frame, image=self.shapes_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_shapes)
        self.shapes_button.pack()

        # Numbers button with frame
        self.numbers_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.numbers_frame.place(relx=0.8, rely=0.4, anchor="center", width=frame_size, height=frame_size)
        self.numbers_button = tk.Button(self.numbers_frame, image=self.numbers_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_numbers)
        self.numbers_button.pack()

        # Chinese Alphabet button with frame
        self.chi_alphabet_frame = tk.Frame(self.canvas, bg="#6096ba", highlightthickness=border_width, highlightbackground="black")
        self.chi_alphabet_frame.place(relx=0.5, rely=0.7, anchor="center", width=frame_size, height=frame_size)
        self.chi_alphabet_button = tk.Button(self.chi_alphabet_frame, image=self.chi_alphabet_icon, bd=0, bg="#6096ba", activebackground="#6096ba", command=open_chi_alphabet)
        self.chi_alphabet_button.pack()

        # Labels
        self.colors_label = tk.Label(self.canvas, text="1. Colors", font=label_font, fg="white", bg="#6096ba")
        self.colors_label.place(relx=0.2, rely=0.5, anchor="center")

        self.animals_label = tk.Label(self.canvas, text="2. Animals", font=label_font, fg="white", bg="#6096ba")
        self.animals_label.place(relx=0.4, rely=0.5, anchor="center")

        self.shapes_label = tk.Label(self.canvas, text="3. Shapes", font=label_font, fg="white", bg="#6096ba")
        self.shapes_label.place(relx=0.6, rely=0.5, anchor="center")

        self.numbers_label = tk.Label(self.canvas, text="4. Numbers", font=label_font, fg="white", bg="#6096ba")
        self.numbers_label.place(relx=0.8, rely=0.5, anchor="center")

        self.chi_alphabet_label = tk.Label(self.canvas, text="5. Chinese Alphabet", font=label_font, fg="white", bg="#6096ba")
        self.chi_alphabet_label.place(relx=0.5, rely=0.8, anchor="center")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"), bg="white", fg="black", bd=2, command=lambda: show_frame(ChiModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")  # Align to the bottom-left

        # Key bindings for navigation
        root.bind("1", lambda event: open_colors())         # Press "1" for Colors
        root.bind("2", lambda event: open_animals())        # Press "2" for Animals
        root.bind("3", lambda event: open_shapes())         # Press "3" for Shapes
        root.bind("4", lambda event: open_numbers())        # Press "4" for Numbers
        root.bind("5", lambda event: open_chi_alphabet())   # Press "5" for Chinese Alphabet
        root.bind("6", lambda event: self.back_button.invoke())  # Press "6" for Back to ChiModePage

class ChiColors(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        self.title = tk.Label(self.canvas, text="Colors", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")
        root.bind("1", lambda event: self.back_button.invoke())

class ChiAnimals(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        self.title = tk.Label(self.canvas, text="Animals", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")
        root.bind("1", lambda event: self.back_button.invoke())

class ChiShapes(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        self.title = tk.Label(self.canvas, text="Shapes", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")
        root.bind("1", lambda event: self.back_button.invoke())

class ChiNumbers(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        self.title = tk.Label(self.canvas, text="Numbers", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")
        root.bind("1", lambda event: self.back_button.invoke())

class ChiAlphabet(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)
        self.canvas.configure(bg="#6096ba")

        self.title = tk.Label(self.canvas, text="Chinese Alphabet", font=("League Spartan", 48, "bold"), fg="white", bg="#6096ba")
        self.title.place(relx=0.5, rely=0.1, anchor="center")

        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiTutoring))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")
        root.bind("1", lambda event: self.back_button.invoke())

class ChiDrills(DynamicFrame):
    def __init__(self, parent):
        super().__init__(parent, None)  # No background image
        self.canvas.configure(bg="#6096ba")

        # Title
        self.title = tk.Label(self.canvas, text="Drills", font=("League Spartan", 48, "bold"),
                              fg="white", bg="#6096ba")
        self.title.place(relx=0.1, rely=0.1, anchor="w")

        # New Buttons
        self.words_button = tk.Button(self.canvas, text="Words", font=button_font,
                                      bg="white", fg="black", bd=2)
        self.words_button.place(relx=0.4, rely=0.25, anchor="center")

        self.phrases_button = tk.Button(self.canvas, text="Phrases", font=button_font,
                                        bg="white", fg="black", bd=2)
        self.phrases_button.place(relx=0.6, rely=0.25, anchor="center")

        # Left box for "Speak"
        self.speak_frame = tk.Frame(self.canvas, bg="#8abee6",
                                    highlightthickness=2, highlightbackground="black")
        self.speak_frame.place(relx=0.3, rely=0.5, anchor="center", width=300, height=300)

        self.speak_label = tk.Label(self.speak_frame, text="Speak", font=("League Spartan", 16),
                                    fg="white", bg="#8abee6")
        self.speak_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Right box for "Translated"
        self.translated_frame = tk.Frame(self.canvas, bg="#8abee6",
                                         highlightthickness=2, highlightbackground="black")
        self.translated_frame.place(relx=0.7, rely=0.5, anchor="center", width=300, height=300)

        self.translated_label = tk.Label(self.translated_frame, text="Translated", font=("League Spartan", 16),
                                         fg="white", bg="#8abee6")
        self.translated_label.place(relx=0.05, rely=0.05, anchor="nw")

        # Back button
        self.back_button = tk.Button(self.canvas, text="BACK", font=("League Spartan", 16, "bold"),
                                     bg="white", fg="black", bd=2,
                                     command=lambda: show_frame(ChiModePage))
        self.back_button.place(relx=0.05, rely=0.9, anchor="w")

        root.bind("1", lambda event: self.back_button.invoke())



show_frame(MainPage)


root.mainloop()