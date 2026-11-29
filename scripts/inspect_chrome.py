import subprocess

cmd = ['powershell', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \"name = 'chrome.exe'\" | Select-Object ProcessId, CommandLine | ForEach-Object { $_.ProcessId.ToString() + ' ::: ' + $_.CommandLine }"]
res = subprocess.run(cmd, capture_output=True, text=True)
for line in res.stdout.splitlines():
    if '--' in line:
        print(line[:250])
