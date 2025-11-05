import tkinter as tk
from tkinter import ttk, messagebox
import calendar
from datetime import datetime, timedelta
import json
import os

class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Virtual Calendar")
        self.root.geometry("900x700")
        
        # Current date tracking
        self.current_date = datetime.now()
        self.selected_date = None
        
        # Events storage
        self.events_file = "calendar_events.json"
        self.events = self.load_events()
        
        # Create UI
        self.create_widgets()
        self.display_calendar()
        
    def load_events(self):
        """Load events from JSON file"""
        if os.path.exists(self.events_file):
            try:
                with open(self.events_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_events(self):
        """Save events to JSON file"""
        with open(self.events_file, 'w') as f:
            json.dump(self.events, f, indent=2)
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Top frame for navigation
        top_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Navigation buttons
        btn_prev = tk.Button(top_frame, text="◀ Previous", command=self.prev_month,
                            bg="#3498db", fg="white", font=("Arial", 10, "bold"),
                            padx=10, pady=5)
        btn_prev.pack(side=tk.LEFT, padx=5, pady=10)
        
        self.month_label = tk.Label(top_frame, text="", font=("Arial", 16, "bold"),
                                   bg="#2c3e50", fg="white")
        self.month_label.pack(side=tk.LEFT, expand=True, padx=20)
        
        btn_next = tk.Button(top_frame, text="Next ▶", command=self.next_month,
                            bg="#3498db", fg="white", font=("Arial", 10, "bold"),
                            padx=10, pady=5)
        btn_next.pack(side=tk.LEFT, padx=5, pady=10)
        
        btn_today = tk.Button(top_frame, text="Today", command=self.go_to_today,
                             bg="#27ae60", fg="white", font=("Arial", 10, "bold"),
                             padx=10, pady=5)
        btn_today.pack(side=tk.LEFT, padx=5, pady=10)
        
        # Main content frame
        content_frame = tk.Frame(self.root)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Calendar frame (left side)
        calendar_frame = tk.Frame(content_frame, relief=tk.RAISED, borderwidth=2)
        calendar_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Day headers
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, day in enumerate(days):
            label = tk.Label(calendar_frame, text=day, font=("Arial", 10, "bold"),
                           bg="#34495e", fg="white", width=10)
            label.grid(row=0, column=i, sticky="nsew", padx=1, pady=1)
        
        # Calendar grid
        self.day_buttons = []
        for week in range(6):
            week_buttons = []
            for day in range(7):
                btn = tk.Button(calendar_frame, text="", font=("Arial", 10),
                              width=10, height=3, bg="white",
                              command=lambda w=week, d=day: self.select_date(w, d))
                btn.grid(row=week+1, column=day, sticky="nsew", padx=1, pady=1)
                week_buttons.append(btn)
            self.day_buttons.append(week_buttons)
        
        # Configure grid weights
        for i in range(7):
            calendar_frame.grid_columnconfigure(i, weight=1)
        for i in range(7):
            calendar_frame.grid_rowconfigure(i, weight=1)
        
        # Events panel (right side)
        events_frame = tk.Frame(content_frame, relief=tk.RAISED, borderwidth=2, width=250)
        events_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 0))
        events_frame.pack_propagate(False)
        
        # Events header
        tk.Label(events_frame, text="Events", font=("Arial", 14, "bold"),
                bg="#2c3e50", fg="white", pady=10).pack(fill=tk.X)
        
        # Selected date label
        self.selected_date_label = tk.Label(events_frame, text="Select a date",
                                           font=("Arial", 10), pady=5)
        self.selected_date_label.pack(fill=tk.X, padx=5)
        
        # Events list
        list_frame = tk.Frame(events_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.events_listbox = tk.Listbox(list_frame, font=("Arial", 10),
                                        yscrollcommand=scrollbar.set)
        self.events_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.events_listbox.yview)
        
        # Buttons frame
        buttons_frame = tk.Frame(events_frame)
        buttons_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(buttons_frame, text="Add Event", command=self.add_event,
                 bg="#27ae60", fg="white", font=("Arial", 10, "bold")).pack(fill=tk.X, pady=2)
        tk.Button(buttons_frame, text="Delete Event", command=self.delete_event,
                 bg="#e74c3c", fg="white", font=("Arial", 10, "bold")).pack(fill=tk.X, pady=2)
    
    def display_calendar(self):
        """Display the calendar for current month"""
        year = self.current_date.year
        month = self.current_date.month
        
        # Update month label
        self.month_label.config(text=f"{calendar.month_name[month]} {year}")
        
        # Get calendar data
        cal = calendar.monthcalendar(year, month)
        today = datetime.now().date()
        
        # Clear and update calendar
        for week_idx, week in enumerate(cal):
            for day_idx, day in enumerate(week):
                btn = self.day_buttons[week_idx][day_idx]
                
                if day == 0:
                    btn.config(text="", state=tk.DISABLED, bg="#ecf0f1")
                else:
                    btn.config(text=str(day), state=tk.NORMAL, bg="white")
                    
                    # Highlight today
                    date_obj = datetime(year, month, day).date()
                    if date_obj == today:
                        btn.config(bg="#3498db", fg="white", font=("Arial", 10, "bold"))
                    
                    # Mark days with events
                    date_str = date_obj.strftime("%Y-%m-%d")
                    if date_str in self.events:
                        btn.config(bg="#f39c12", fg="white")
        
        # Hide extra week rows if needed
        for week_idx in range(len(cal), 6):
            for day_idx in range(7):
                self.day_buttons[week_idx][day_idx].config(text="", state=tk.DISABLED, bg="#ecf0f1")
    
    def select_date(self, week, day):
        """Handle date selection"""
        year = self.current_date.year
        month = self.current_date.month
        
        cal = calendar.monthcalendar(year, month)
        day_num = cal[week][day]
        
        if day_num == 0:
            return
        
        self.selected_date = datetime(year, month, day_num).date()
        self.selected_date_label.config(text=f"Events for {self.selected_date.strftime('%B %d, %Y')}")
        
        # Load events for selected date
        self.load_day_events()
    
    def load_day_events(self):
        """Load events for the selected date"""
        self.events_listbox.delete(0, tk.END)
        
        if self.selected_date:
            date_str = self.selected_date.strftime("%Y-%m-%d")
            if date_str in self.events:
                for event in self.events[date_str]:
                    self.events_listbox.insert(tk.END, f"{event['time']} - {event['title']}")
    
    def add_event(self):
        """Add a new event"""
        if not self.selected_date:
            messagebox.showwarning("No Date Selected", "Please select a date first.")
            return
        
        # Create dialog window
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Event")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        tk.Label(dialog, text="Event Title:", font=("Arial", 10)).pack(pady=(10, 0))
        title_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        title_entry.pack(pady=5)
        title_entry.focus()
        
        # Time
        tk.Label(dialog, text="Time (HH:MM):", font=("Arial", 10)).pack(pady=(10, 0))
        time_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        time_entry.insert(0, "09:00")
        time_entry.pack(pady=5)
        
        # Description
        tk.Label(dialog, text="Description (optional):", font=("Arial", 10)).pack(pady=(10, 0))
        desc_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        desc_entry.pack(pady=5)
        
        def save_event():
            title = title_entry.get().strip()
            time = time_entry.get().strip()
            description = desc_entry.get().strip()
            
            if not title:
                messagebox.showwarning("Missing Title", "Please enter an event title.")
                return
            
            date_str = self.selected_date.strftime("%Y-%m-%d")
            if date_str not in self.events:
                self.events[date_str] = []
            
            self.events[date_str].append({
                "title": title,
                "time": time,
                "description": description
            })
            
            self.save_events()
            self.load_day_events()
            self.display_calendar()
            dialog.destroy()
            messagebox.showinfo("Success", "Event added successfully!")
        
        # Buttons
        btn_frame = tk.Frame(dialog)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Save", command=save_event,
                 bg="#27ae60", fg="white", font=("Arial", 10, "bold"),
                 width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy,
                 bg="#95a5a6", fg="white", font=("Arial", 10, "bold"),
                 width=10).pack(side=tk.LEFT, padx=5)
    
    def delete_event(self):
        """Delete selected event"""
        selection = self.events_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Event Selected", "Please select an event to delete.")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this event?"):
            date_str = self.selected_date.strftime("%Y-%m-%d")
            index = selection[0]
            
            if date_str in self.events:
                del self.events[date_str][index]
                if not self.events[date_str]:
                    del self.events[date_str]
                
                self.save_events()
                self.load_day_events()
                self.display_calendar()
                messagebox.showinfo("Success", "Event deleted successfully!")
    
    def prev_month(self):
        """Go to previous month"""
        self.current_date = self.current_date.replace(day=1) - timedelta(days=1)
        self.current_date = self.current_date.replace(day=1)
        self.display_calendar()
    
    def next_month(self):
        """Go to next month"""
        if self.current_date.month == 12:
            self.current_date = self.current_date.replace(year=self.current_date.year + 1, month=1)
        else:
            self.current_date = self.current_date.replace(month=self.current_date.month + 1)
        self.display_calendar()
    
    def go_to_today(self):
        """Go to current month"""
        self.current_date = datetime.now()
        self.display_calendar()

def main():
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
