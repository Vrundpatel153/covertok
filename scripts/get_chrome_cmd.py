import subprocess

out = subprocess.check_output(['powershell', '-Command', "Get-CimInstance Win32_Process -Filter \"name = 'chrome.exe'\" | Select-Object ProcessId, CommandLine | Format-List"]).decode('utf-8', errors='ignore')
print(out[:1000])
