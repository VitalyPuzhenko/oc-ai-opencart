from db.mysql import execute

def save_task(task):
    sql = """
    INSERT INTO oc_ai_tasks (source, author, intent, text, url)
    VALUES (%s, %s, %s, %s, %s)
    """
    return execute(sql, (
        task["source"],
        task["author"],
        task["intent"],
        task["text"],
        task["url"]
    ))