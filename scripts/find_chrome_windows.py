import subprocess

cmd = ['powershell', '-NoProfile', '-Command', "Get-Process chrome | Where-Object { $_.MainWindowTitle -ne '' } | Select-Object Id, MainWindowTitle | Format-Table -AutoSize"]
res = subprocess.run(cmd, capture_output=True, text=True)
print(res.stdout)
