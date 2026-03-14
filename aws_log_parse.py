# def log_parse():
#     try:
#         Timestamp, Level, Event, Instance, Region = input("Provide log: ").split()
#     except TypeError:
#         print("Invalid log format")
#         return
    
#     print(f"Timestamp: {Timestamp}\n" 
#           f"Level: {Level}\n"
#           f"Event: {Event}\n" 
#           f"Instance ID: {Instance}\n" 
#           f"Region: {Region}"
#           )

# log_parse()

# def log_parse2():
#     log = input("Provide log: ")
#     parts = log.split()

#     print(f"Timestamp: {parts[0]}\n" 
#           f"Level: {parts[1]}\n"
#           f"Event: {parts[2]}\n" 
#           f"Instance ID: {parts[3]}\n" 
#           f"Region: {parts[4]}"
#           )
    
# log_parse2()

def error_detector(logs):
    errors = 0

    for log in logs:
        parts = log.split()

        if parts[1] == "ERROR":
            errors = sum(1 for log in logs if "ERROR" in log)
            print(f"{parts[1]} {parts[2]}")

    print("")
    print(f"Total logs: {len(logs)}")
    print(f"Errors: {errors}")
        
        

error_detector(logs = [
"2026-03-12 INFO instance-started",
"2026-03-12 ERROR instance-crashed",
"2026-03-12 INFO instance-running",
"2026-03-12 ERROR disk-full"
])   
