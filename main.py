from fetch_logs import get_failed_logs
from analyze_logs import analyze_logs
from send_alert import send_alert

def main():
    print("🔍 Fetching pipeline logs...")
    
    print("🤖 Analyzing logs with AI...")
    analysis = analyze_logs()
    
    print("📧 Sending email alert...")
    send_alert(analysis)
    
    print("✅ Done!")

if __name__ == "__main__":
    main()
