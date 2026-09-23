import random 
from datetime import datetime, timedelta

LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

MESSAGES = {
    "DEBUG": ["Cache miss for key {}", "Entering function process_data"],
    "INFO": ["User {} logged in", "Request completed in {}ms", "Scheduled task started"],
    "WARNING": ["Disk usage at {}%", "Slow query detected: {}ms", "Deprecated API called"],
    "ERROR": ["Failed to connect to database", "File not found: {}", "Timeout while fetching {}"],
    "CRITICAL": ["Service unresponsive", "Out of memory", "Database connection pool exhausted"],
 }

def random_message(level): 
    msg = random.choice(MESSAGES[level])
    if "{}" in msg: 
        msg = msg.format(random.randint(1, 999)) 
    return msg

def generate_logs (num_lines=500, filename="sample.log"): 
    start_time = datetime.now() - timedelta(days=2) 
    with open(filename, "w") as f: 
        current_time = start_time
        for _ in range(num_lines): 
            current_time += timedelta(seconds=random.randint(1, 120))
            level = random.choices(LEVELS, weights=[10, 50, 20, 15, 5])[0]
            message = random_message(level)
            line = f"{current_time.strftime('%Y-%m-%d %H:%M:%S')} {level:<8} {message}\n"
            f.write(line)
    print(f"Generate {num_lines} log lines in {filename}")

if __name__ == "__main__":
    generate_logs()
