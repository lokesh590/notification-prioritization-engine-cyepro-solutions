def decide_notification(event):
    # Temporary simple logic
    if event.priority_hint >= 8:
        return "NOW", "High priority event"
    elif event.priority_hint >= 4:
        return "LATER", "Medium priority"
    else:
        return "NEVER", "Low priority"