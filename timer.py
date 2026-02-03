class TimerManager:
    def __init__(self, app):
        self.app = app
        self.timer_running = False
        self.remaining_seconds = 120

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

