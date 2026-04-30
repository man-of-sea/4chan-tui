import re

def strip_html(text):
    if not text:
        return ""

    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<a[^>]*>(.*?)</a>", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("&gt;", ">")
    text = text.replace("&lt;", "<")
    text = text.replace("&amp;", "&")
    text = text.replace("&quot;", '"')
    text = text.replace("&#039;", "'")
    return text.strip()

def format_post(post):
    post_no = post.get("no", "?")
    name = post.get("name", "Anonymous")
    comment = strip_html(post.get("com", ""))
    filename = post.get("filename", "")
    ext = post.get("ext", "")

    lines = []
    lines.append(f"No.{post_no} | {name}")

    if filename:
        lines.append(f"[File: {filename}{ext}]")

    if comment:
        lines.append(comment)

    lines.append("-" * 40)
    return "\n".join(lines)

def format_thread_preview(thread):
    no = thread.get("no", "?")
    subject = thread.get("sub", "No subject")
    replies = thread.get("replies", 0)
    comment = strip_html(thread.get("com", ""))[:100]
    return f"No.{no} | {subject} | {replies} replies\n  {comment}"