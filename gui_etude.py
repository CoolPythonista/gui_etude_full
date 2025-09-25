import os
import random
import datetime
import tkinter
import tkinter.ttk
import tkinter.filedialog

from PIL import Image, ImageTk, ImageFilter, ImageGrab

from named_colors import COLORS




USER_DESKTOP_PATH = os.path.expanduser("~\\Desktop")
CURRENT_WORKDIR = os.getcwd()
SKETCHES_FOLDER = 'sketch'


class App:
    def __init__(self, appname, width, height, bg_window):
        self.appname = appname
        self.width = width
        self.height = height
        self.bg_window = bg_window
        self.current_colors = []
        self.colors_amount = 6
        self.current_color = None
        self.canvas_cursor_x = 0
        self.canvas_cursor_y = 0
        self.brush_size = 10
        self.brush_size_min = 1
        self.brush_size_max = 100
        self.brush_type = tkinter.ROUND
        self.blur_strength = 0.3

    def load_image(self, filename):
        return tkinter.PhotoImage(file=f'bin/{filename}')

    def create_window(self):
        # Main window
        window = tkinter.Tk()
        window.title(self.appname)
        window.geometry(f'{self.width}x{self.height}')
        window_icon_img = self.load_image('mascot.png')
        window.iconphoto(False, window_icon_img)
        window.config(bg=self.bg_window)
        return window

    def reset_color_choice(self):
        for widget in self.current_colors:
            widget.config(borderwidth=2, relief="groove")
        self.current_color = None
        self.canvas.itemconfigure(self.brush_spot_label, fill='white', outline='')

    def choose_color(self, event):
        self.reset_color_choice()
        event.widget.config(borderwidth=2, relief="sunken")
        self.current_color = event.widget['bg']
        self.canvas.itemconfigure(self.brush_spot_label, fill=self.current_color)
        self.canvas.tag_raise(self.brush_spot_label)


    def create_palette(self):
        palette_box = self.place_image('color_section.png', x=10, y=10)
        palette_box.config(bg=self.bg_window)
        colors_chosen = random.sample(sorted(COLORS), self.colors_amount)
        for idx, color in enumerate(colors_chosen):
            height_modifier = 53 * idx
            color_widget = self.place_image(
                bg=color,
                w=4, h=2,
                x=34, y=110 + height_modifier
            )
            color_widget.bind('<Button-1>', self.choose_color)
            self.current_colors.append(color_widget)



    def place_image(self, filename=None, bg=None, w=0, h=0, x=0, y=0):
        if filename:
            self.img = self.load_image(filename)
            widget = tkinter.Label(master=self.WINDOW, image=self.img)
        elif bg:
            widget = tkinter.Label(
                master=self.WINDOW,
                width=w, height=h,
                bg=bg,
                borderwidth=2, relief="groove"
            )
        widget.place(x=x, y=y)
        return widget

    # Button brush type callback
    def change_brush_type(self):
        if self.brush_type == tkinter.ROUND:
            self.brush_type = tkinter.BUTT
            self.button_brush['image'] = self.buttom_line_brush_img
        else:
            self.brush_type = tkinter.ROUND
            self.button_brush['image'] = self.buttom_spot_brush_img
            
    
    # Button changes brush type
    def create_brush_type_button(self):
        self.buttom_spot_brush_img = self.load_image('spot_brush.png')
        self.buttom_line_brush_img = self.load_image('line_brush.png')
        
        self.button_brush = tkinter.Button(
            master=self.WINDOW,
            image=self.buttom_spot_brush_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.change_brush_type)
        self.button_brush.place(x=32, y=50)

    # Button random callback     
    def update_palette_colors(self):
        self.reset_color_choice()
        for color_widget in self.current_colors:
            color_widget.config(bg=f'#{os.urandom(3).hex()}')

    # Button randomises colors
    def create_random_button(self):
        self.button_random_img = self.load_image('mascot_random_small.png')
        self.button_random = tkinter.Button(
            master=self.WINDOW,
            image=self.button_random_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.update_palette_colors)
        self.button_random.place(x=32, y=430)
        
    # Button load as sketch callback
    def canvas_load_sketch_image(self):
        filename = tkinter.filedialog.askopenfilename(
            initialdir=os.path.join(CURRENT_WORKDIR, SKETCHES_FOLDER),
            title='Select image file',
            filetype=[('All files', '*.*')]
        )

        if filename:
            self.canvas.delete('all')

            img_obj_pil = Image.open(filename)
            img_obj_pil = img_obj_pil.convert("L")
            img_obj_pil = img_obj_pil.filter(ImageFilter.CONTOUR)

            if img_obj_pil.width > self.canvas.winfo_width():
                reduce_ratio = self.canvas.winfo_width() / img_obj_pil.width  
                img_obj_pil = img_obj_pil.resize(
                    (int(img_obj_pil.width * reduce_ratio) - 10,
                     int(img_obj_pil.height * reduce_ratio) - 10)
                )
            if img_obj_pil.height > self.canvas.winfo_height():
                reduce_ratio = self.canvas.winfo_height() / img_obj_pil.height

                img_obj_pil = img_obj_pil.resize(
                    (int(img_obj_pil.width * reduce_ratio) - 10,
                     int(img_obj_pil.height * reduce_ratio) - 10)
                )
            self.img_obj_tk = ImageTk.PhotoImage(img_obj_pil)
            self.canvas_sketch = self.canvas.create_image(
                self.canvas.winfo_width() - img_obj_pil.width * 0.8,
                self.canvas.winfo_height() - img_obj_pil.height/2 - 5,
                image=self.img_obj_tk
            )

            self.create_current_brush_spot_label()
            self.canvas.itemconfigure(self.brush_spot_label, fill=self.current_color)
            self.canvas.tag_raise(self.brush_spot_label)

    # Button loads sketch image
    def create_load_sketch_button(self):
        self.buttom_load_sketch_img = self.load_image('mascot_load_sketch_small.png')
        buttom_load_sketch_img = tkinter.Button(
            master=self.WINDOW,
            image=self.buttom_load_sketch_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.canvas_load_sketch_image
        )
        buttom_load_sketch_img.place(x=385, y=541)
        
    # Button load callback
    def canvas_load_image(self):
        filename = tkinter.filedialog.askopenfilename(
            initialdir=os.path.join(CURRENT_WORKDIR, SKETCHES_FOLDER),
            title='Select image file',
            filetype=[('All files', '*.*')]
        )

        if filename:
            self.canvas.delete('all')
        
            img_obj_pil = Image.open(filename)
            if img_obj_pil.width > self.canvas.winfo_width():
                reduce_ratio = self.canvas.winfo_width() / img_obj_pil.width  
                img_obj_pil = img_obj_pil.resize(
                    (int(img_obj_pil.width * reduce_ratio) - 10,
                     int(img_obj_pil.height * reduce_ratio) - 10)
                )
            if img_obj_pil.height > self.canvas.winfo_height():
                reduce_ratio = self.canvas.winfo_height() / img_obj_pil.height

                img_obj_pil = img_obj_pil.resize(
                    (int(img_obj_pil.width * reduce_ratio) - 10,
                     int(img_obj_pil.height * reduce_ratio) - 10)
                )
            self.img_obj_tk = ImageTk.PhotoImage(img_obj_pil)
            self.canvas_sketch = self.canvas.create_image(
                self.canvas.winfo_width() - img_obj_pil.width * 0.8,
                self.canvas.winfo_height() - img_obj_pil.height/2 - 5,
                image=self.img_obj_tk
            )

            self.create_current_brush_spot_label()
            self.canvas.itemconfigure(self.brush_spot_label, fill=self.current_color)
            self.canvas.tag_raise(self.brush_spot_label)

    # Button loads image
    def create_load_button(self):
        self.buttom_load_img = self.load_image('mascot_load_small.png')
        buttom_load = tkinter.Button(
            master=self.WINDOW,
            image=self.buttom_load_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.canvas_load_image
        )
        buttom_load.place(x=320, y=541)

    # Button save callback:
    def canvas_save_canvas_to_image(self):
        datetime_id = datetime.datetime.now().strftime('%y%m%d%H%M%S')
        filename = f'{self.filename_entry.get()}_{datetime_id}.png'
        save_filepath = os.path.join(USER_DESKTOP_PATH, filename)
        
        x1 = self.WINDOW.winfo_rootx() + self.canvas.winfo_x()
        y1 = self.WINDOW.winfo_rooty() + self.canvas.winfo_y()
        x2 = x1 + self.canvas.winfo_width()
        y2 = y1 + self.canvas.winfo_height()
        canvas_shot = ImageGrab.grab()
        canvas_shot = canvas_shot.crop((x1, y1, x2, y2))
        
        canvas_shot = canvas_shot.filter(ImageFilter.GaussianBlur(radius=self.blur_strength))
        canvas_shot.save(save_filepath)
        
    # Button saves sketch image
    def create_save_button(self):
        self.buttom_save_img = self.load_image('mascot_save_small.png')
        buttom_save = tkinter.Button(
            master=self.WINDOW,
            image=self.buttom_save_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.canvas_save_canvas_to_image
        )
        buttom_save.place(x=550, y=541)

    # Save filename entry.
    def create_save_filename_entry(self):
        self.filename_entry = tkinter.Entry(
            master=self.WINDOW,
            font=('arial', 25),
            bg='white',
            width=23
        )
        self.filename_entry.place(x=615, y=541)

    # Canvas callbacks
    def set_current_cur_xy(self, event):
        self.canvas_cursor_x, self.canvas_cursor_y = event.x, event.y
        self.make_art(event)

    def make_art(self, event):
        self.show_current_brush_spot_label(event)
        if self.current_color:
            self.canvas.create_line(
                [self.canvas_cursor_x, self.canvas_cursor_y, event.x, event.y],
                width=self.brush_size,
                fill=self.current_color,
                capstyle=self.brush_type,
                smooth=True
            )
            if self.brush_type == tkinter.ROUND:
                self.canvas_cursor_x, self.canvas_cursor_y = event.x, event.y

    
    def create_current_brush_spot_label(self):
        self.brush_spot_label = self.canvas.create_oval(
            0, 0, 0 + self.brush_size, 0 + self.brush_size, outline=''
        )
        
    def show_current_brush_spot_label(self, event):
        modify_to_center = int(self.brush_size / 2)
        self.canvas.coords(
            self.brush_spot_label,
            event.x - modify_to_center, event.y - modify_to_center,
            event.x + modify_to_center, event.y + modify_to_center)

    def change_brush_size_with_wheel(self, event, modifier=5):
        if event.delta > 0 and self.brush_size < self.brush_size_max:
            self.brush_size += modifier
        elif event.delta < 0 and self.brush_size > self.brush_size_min:
            self.brush_size -= modifier
        if self.brush_size > self.brush_size_max:
             self.brush_size = self.brush_size_max
        elif self.brush_size < self.brush_size_min:
             self.brush_size = self.brush_size_min
            
        self.brush_slider_size_label['text'] = f'{self.brush_size:>3.0f}'
        self.brush_slider_value.set(self.brush_size)
        self.show_current_brush_spot_label(event)

    # Canvas
    def create_canvas(self):
        self.canvas = tkinter.Canvas(
            master=self.WINDOW,
            width=930,
            height=510,
            bg='white',
            cursor='tcross'
        )
        self.canvas.bind('<Motion>', self.show_current_brush_spot_label)
        self.canvas.bind('<Button-1>', self.set_current_cur_xy)
        self.canvas.bind('<B1-Motion>', self.make_art)
        self.canvas.bind('<MouseWheel>', self.change_brush_size_with_wheel)
        self.canvas.place(x=100, y=10)

    # Slider callbacks
    def brush_slider_changed(self, value):
        self.brush_size = self.brush_slider_value.get()
        self.brush_slider_size_label['text'] = f'{self.brush_size:>3.0f}'

    def create_brush_slider_size_label(self):
        self.brush_slider_size_label = tkinter.Label(
            master=self.WINDOW,
            text=f'{self.brush_size:>3.0f}',
            bg=self.bg_window,
            fg='white',
            font=('arial', 20)
        )
        self.brush_slider_size_label.place(x=200, y=542)

    # Slider
    def create_brush_slider(self):
        self.brush_slider_value = tkinter.DoubleVar()
        self.brush_slider_value.set(self.brush_size)
        style = tkinter.ttk.Style()
        style.configure('TScale', background=self.bg_window)
        self.brush_slider = tkinter.ttk.Scale(
            master=self.WINDOW,
            from_=1, to=100,
            command=self.brush_slider_changed,
            variable=self.brush_slider_value)
        self.brush_slider.place(x=99, y=550)
     
    def run(self):
        self.WINDOW = self.create_window()
        self.create_palette()
        self.create_brush_type_button()
        self.create_random_button()
        self.create_load_button()
        self.create_load_sketch_button()
        self.create_save_button()
        self.create_save_filename_entry()
        self.create_canvas()
        self.create_current_brush_spot_label()
        self.create_brush_slider()
        self.create_brush_slider_size_label()
          
        self.WINDOW.mainloop()


def main():
    app = App('@Etude', 1050, 600, bg_window='#474747')
    app.run()




if __name__ == '__main__':
    main()











