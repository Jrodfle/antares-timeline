from sqlalchemy.orm import Session
from . import models

def seed(db: Session):
    # Only seed if empty
    if db.query(models.Group).count() > 0:
        return

    # Groups / Rows (order matters)
    groups = [
        ("Tech Lead - David", "Web"),
        ("Olga", "Web"),
        ("Mark", "Web"),
        ("Natalia", "Web"),
        ("Dan B", "Web"),
        ("Jess", "Web"),
        ("Adam", "Web"),
        ("QA Lead - Sam", "QA"),
        ("Stefan", "Web"),
        ("Liam", "Web"),
        ("Chris", "Web"),
        ("Margarita - PM", "PM"),
        ("Jonathan - DM", "PM"),
        ("Mobile", "Mobile"),
        ("Tech Lead - Edu", "Mobile"),
        ("Ilya", "Mobile"),
        ("Terrence", "Mobile"),
        ("QA Lead - Mike", "QA"),
        ("Annual Leave", "Org"),
        ("Company Days", "Org"),
        ("Public Holidays", "Org"),
    ]
    for idx, (name, team) in enumerate(groups):
        g = models.Group(name=name, team=team, sort_order=idx)
        db.add(g)
    db.flush()

    # Templates (predefined project/blocks)
    templates = [
        ("Popularity - Dev", "Dev", 10, "#b8d9ff"),
        ("Relevancy - Dev", "Dev", 10, "#ffd9cc"),
        ("Automation", "QA", 10, "#ffe36f"),
        ("R127", "Dev", 5, "#ffe36f"),
        ("Scheduling Post - QA", "QA", 10, "#f6c6f6"),
        ("P&R Plan", "PM", 4, "#d0cfdc"),
        ("Pop & Rel - QA", "QA", 12, "#f6c6f6"),
        ("Feed Scheduling Post - QA", "QA", 10, "#f6c6f6"),
        ("Regression", "QA", 7, "#ffd15c"),
        ("Regression Bugs", "QA", 7, "#ffd15c"),
        ("Scheduling", "QA", 5, "#d6f5d6"),
        ("Peer to Peer View", "QA", 3, "#c0e0a0"),
        ("Annual Leave", "Leave", 5, "#cfcfcf"),
        ("Release", "Release", 1, "#a6e39d"),
        ("Custom Feed Cards", "Dev", 7, "#b3e5c3"),
        ("Awaiting QA", "QA", 3, "#e1e1e1"),
        ("Other", "Other", 2, "#a1e4b7"),
    ]
    for title, category, days, color in templates:
        t = models.Template(title=title, category=category, default_duration_days=days, color=color)
        db.add(t)

    db.commit()
