async def process_media(client, message, ubot, chat_id, msg_id, target_chat):
    # ... (same as before)
    file_path = None # Track karein
    try:
        # ... (download/copy logic)
        if need_download:
            file_path = await ubot.download_media(msg)
            # ... send file
            return True
    except FloodWait as e:
        # ...
    finally:
        if file_path and os.path.exists(file_path):
            os.remove(file_path) # Cleanup guarantee

# link_handler mein:
async def link_handler(client, message):
    # ...
    active_tasks[user_id] = "running"
    try:
        for msg_id in range(start, end + 1):
            # ...
            success = await process_media(...)
            if success:
                await increment_usage(user_id) # Sirf success par limit badhao
                count += 1
            # ...
    finally:
        if user_id in active_tasks:
            del active_tasks[user_id] # Error aane par bhi state clear
