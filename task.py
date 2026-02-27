class Task:
    # Class variable to track the last used ID
    _last_id = 0
    
    def __init__(self, title, description="", task_type="", start_date="", end_date="", status="pending", code=None):
        """
        Initialize a new task
        
        Args:
            title: Task title (required)
            description: Task description (optional)
            task_type: Type of task (e.g., 'work', 'personal', 'urgent')
            start_date: Start date (format: YYYY-MM-DD)
            end_date: End/due date (format: YYYY-MM-DD)
            status: Task status (default: 'pending')
            code: Unique task code (auto-generated if not provided)
        """
        self.code = code if code else self._generate_code()
        self.title = title
        self.description = description
        self.task_type = task_type
        self.start_date = start_date
        self.end_date = end_date
        self.status = status
    
    @classmethod
    def _generate_code(cls):
        """Generate a unique sequential task code"""
        cls._last_id += 1
        return str(cls._last_id)
    
    def to_dict(self):
        """Convert task to dictionary for JSON serialization"""
        return {
            "code": self.code,
            "title": self.title,
            "description": self.description,
            "task_type": self.task_type,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "status": self.status
        }
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Task(code='{self.code}', title='{self.title}', status='{self.status}')"