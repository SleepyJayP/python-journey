def log_reading(free):
    with open("guardian_log.txt", "a") as file:
        file.write(f"Disk check: {free}% free\n")
        if free < 20:
            file.write("Warning: Low disk space!\n")

log_reading(70)
log_reading(15)

