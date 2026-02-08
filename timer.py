class TimerManager:
    def __init__(self, app):
        self.app = app
        self.timer_running = False
        self.remaining_seconds = 120

        # scroll the text
        self.scroll_running = False
        self.scroll_speed = 3

    def start_timer(self):
        if self.timer_running:
           return

        self.timer_running = True
        self.remaining_seconds = 120
        self.update_timer_display()
        self.run_timer()

    def run_timer(self):
        if not self.timer_running:
            return

        if self.remaining_seconds <= 0:
            self.timer_running = False
            self.app.status_bar.center_canvas.itemconfig(self.app.center_text_id, text="DONE")
            return

        self.update_timer_display()
        self.remaining_seconds -= 1
        self.app.after(1000, self.run_timer)

    def reset_timer(self):
        self.timer_running = False
        self.remaining_seconds = 120
        self.app.status_bar.center_canvas.itemconfig(self.app.status_bar.center_text_id, text="READY")

    def update_timer_display(self):
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        time_str = f"{minutes:02d}:{seconds:02d}"

        self.app.status_bar.center_canvas.itemconfig(
            self.app.status_bar.center_text_id,
            text=time_str
        )

    def stop_scrolling_text(self):
        self.scroll_running = False


    def scroll_text_step(self):
        if not self.scroll_running:
            return

        canvas = self.app.status_bar.center_canvas
        canvas.move(self.scroll_text_id, self.scroll_speed, 0)

        x, y = canvas.coords(self.scroll_text_id)
        canvas_width = canvas.winfo_width()

        # if text goes out right → restart from left
        if x > canvas_width + 200:
            canvas.coords(self.scroll_text_id, -200, y)

        self.app.after(30, self.scroll_text_step)


    def start_scrolling_text(self, text="WASH IN PROGRESS"):
        canvas = self.app.status_bar.center_canvas

        # stop old scrolling if exists
        self.scroll_running = False

        canvas.delete("scroll_text")

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        # start from left (outside screen)
        self.scroll_text_id = canvas.create_text(
            -200,
            h // 2,
            text=text,
            fill="white",
            font=("Arial", 180, "bold"),
            tags="scroll_text"
        )

        self.scroll_running = True
        self.scroll_text_step()


