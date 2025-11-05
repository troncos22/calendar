# Virtual Calendar - Desktop Application

A simple and elegant desktop calendar application built with Python and Tkinter.

## Features

- 📅 Monthly calendar view
- ➕ Add events with title, time, and description
- 🗑️ Delete events
- 🎨 Visual indicators for:
  - Current day (blue highlight)
  - Days with events (orange highlight)
- 💾 Persistent storage (events saved to JSON file)
- 🔄 Easy navigation between months
- 🎯 Quick "Today" button to return to current month

## Requirements

- Python 3.6 or higher
- Tkinter (usually comes pre-installed with Python)

## Installation

1. Make sure Python is installed:
```bash
python --version
```

2. Clone or download this project

3. Run the application:
```bash
python calendar_app.py
```

## Usage

### Navigation
- **Previous/Next buttons**: Navigate between months
- **Today button**: Jump back to the current month

### Adding Events
1. Click on any date in the calendar
2. Click the "Add Event" button
3. Fill in the event details:
   - Title (required)
   - Time (HH:MM format)
   - Description (optional)
4. Click "Save"

### Viewing Events
- Click on any date to see its events in the right panel
- Events are listed with their time and title

### Deleting Events
1. Click on a date with events
2. Select the event from the list
3. Click "Delete Event"
4. Confirm the deletion

## File Structure

```
.
├── calendar_app.py          # Main application file
├── calendar_events.json     # Events storage (created automatically)
└── README.md               # This file
```

## Data Storage

Events are stored in `calendar_events.json` in the same directory as the application. The file is created automatically when you add your first event.

Example format:
```json
{
  "2024-11-05": [
    {
      "title": "Team Meeting",
      "time": "10:00",
      "description": "Discuss project progress"
    }
  ]
}
```

## Customization Ideas

Here are some ways you could extend this application:

1. **Recurring Events**: Add support for daily/weekly/monthly recurring events
2. **Categories**: Add color-coded categories (work, personal, etc.)
3. **Reminders**: Add desktop notifications for upcoming events
4. **Search**: Add ability to search through events
5. **Export**: Export events to iCal or CSV format
6. **Multiple Views**: Add week view or day view
7. **Dark Mode**: Add a dark theme option

## Troubleshooting

### Tkinter not found
If you get an error about Tkinter not being installed:

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
Tkinter should come with Python. If not, reinstall Python from python.org

**Windows:**
Tkinter comes with Python by default

### Events not saving
Make sure you have write permissions in the directory where the application is running.

## License

Free to use and modify for personal or commercial projects.

## Contributing

Feel free to fork and improve this project!

# para convertirlo en una app, ejecutar

pyinstaller --onefile --windowed calendar_app.py