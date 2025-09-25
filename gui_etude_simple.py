import os
import random
import tkinter
import tkinter.ttk

from named_colors import COLORS




class App:
    def __init__(self, appname, width, height, bg_window):
        self.appname = appname
        self.width = width
        self.height = height
        self.bg_window = bg_window
        self.current_colors = []
        self.colors_amount = 7
        self.current_color = None
        self.canvas_cursor_x = 0
        self.canvas_cursor_y = 0
        self.brush_size = 10
        self.brush_type = 'dot'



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
                x=34, y=55 + height_modifier
            )
            color_widget.bind('<Button-1>', self.choose_color)
            self.current_colors.append(color_widget)

    def update_palette_colors(self):
        self.reset_color_choice()
        for color_widget in self.current_colors:
            color_widget.config(bg=f'#{os.urandom(3).hex()}')

    def place_image(self, filename=None, bg=None, w=0, h=0, x=0, y=0):
        if filename:
            self.img = self.load_image(filename)
            widget = tkinter.Label(master=self.WINDOW, image=self.img)
        elif bg:
            widget = tkinter.Label(
                master=self.WINDOW,
                width=w, height=h,
                bg=bg,
                borderwidth=2, relief="groove")
            
        widget.place(x=x, y=y)
        return widget

    def create_random_button(self):
        self.buttom_random_img = self.load_image('mascot_random_small.png')
        buttom_random = tkinter.Button(
            master=self.WINDOW,
            image=self.buttom_random_img,
            bg='white',
            bd=1, relief="ridge",
            command=self.update_palette_colors)
        buttom_random.place(x=32, y=430)

    def set_current_cur_xy(self, event):
        self.canvas_cursor_x, self.canvas_cursor_y = event.x, event.y
        self.make_art(event)

    def make_art(self, event):
        self.show_current_brush_spot_label(event)
        if self.current_color:
            if self.brush_type == 'dot':
                brush = tkinter.ROUND
            elif self.brush_type == 'line':
                brush = tkinter.BUTT
                
            self.canvas.create_line(
                [self.canvas_cursor_x, self.canvas_cursor_y, event.x, event.y],
                width=self.brush_size,
                fill=self.current_color,
                capstyle=brush,
                smooth=True
            )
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

    def create_canvas(self):
        self.canvas = tkinter.Canvas(
            master=self.WINDOW,
            width=930,
            height=510,
            bg='white',
            cursor='tcross'
        )
        self.canvas.bind('<Button-1>', self.set_current_cur_xy)
        self.canvas.bind('<Motion>', self.show_current_brush_spot_label)
        self.canvas.bind('<B1-Motion>', self.make_art)
        self.canvas.place(x=100, y=10)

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
        self.create_random_button()
        self.create_canvas()
        self.create_current_brush_spot_label()
        self.create_brush_slider()
        self.create_brush_slider_size_label()
          
        self.WINDOW.mainloop()

def main():
    app = App('@Etude', 1050, 600, bg_window='#aaa')
    app.run()




if __name__ == '__main__':
    main()











