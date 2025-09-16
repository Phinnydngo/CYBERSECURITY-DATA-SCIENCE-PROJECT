# daily_alerts.py (run daily/hourly)
import pandas as pd
CLEANED_CSV = "day1_network_logs_cleaned.csv"
df = pd.read_csv(CLEANED_CSV)
df['is_failure'] = (df['status']=="FAILURE").astype(int)
ip_group = df.groupby('src_ip').agg(total_attempts=('status','count'), failed_attempts=('is_failure','sum')).reset_index()
ip_group['failure_ratio'] = ip_group['failed_attempts'] / ip_group['total_attempts']
suspicious = ip_group[(ip_group['total_attempts']>=10) & (ip_group['failure_ratio']>=0.5)]
if not suspicious.empty:
    suspicious.to_csv("daily_suspicious_ips.csv", index=False)
    print("Suspicious IPs detected. Saved daily_suspicious_ips.csv")
else:
    print("No suspicious IPs detected.")
