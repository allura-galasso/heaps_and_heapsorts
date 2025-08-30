class Entry:
    def __init__(self, item, priority):
        """
        Initialize an Entry object with the given item and priority.
        """
        self.item = item
        self.priority = priority

    def __eq__(self, other):
        """
        Check if two Entry objects are equal based on their item and priority.
        """
        return self.priority == other.priority

    def __lt__(self, other):
        """
        Check if this Entry object is less than another Entry object based on priority.
        """
        return self.priority < other.priority

    def __le__(self, other):
        """
        Check if this Entry object is less than or equal to another Entry object based on priority.
        """
        return self.priority <= other.priority

    def __repr__(self):
        """
        Return a string representation of the Entry object.
        """
        return f"Entry(item={self.item}, priority={self.priority})"
