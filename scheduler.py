import schedule
import time
import main
from datetime import datetime

def job():
    print(f"\n[Scheduler] Starting scheduled job at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    try:
        main.main()
        print("[Scheduler] Job finished successfully.")
    except Exception as e:
        print(f"[Scheduler] Job failed with error: {e}")

if __name__ == "__main__":
    scheduled_time = "11:00"
    print(f"=== Instagram Bot Scheduler Started ===")
    print(f"The bot will run daily at {scheduled_time} (local time).")
    print("Press Ctrl+C to stop.")
    
    # Schedule the job
    schedule.every().day.at(scheduled_time).do(job)
    
    # Also run once immediately on start? No, user asked to schedule.
    # But usually good to know it works. We'll stick to schedule.
    
    while True:
        schedule.run_pending()
        time.sleep(60) # Check every minute
