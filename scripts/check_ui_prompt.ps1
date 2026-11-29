Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes

$desktop = [System.Windows.Automation.AutomationElement]::RootElement
$condition = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ControlTypeProperty, [System.Windows.Automation.ControlType]::Window)
$windows = $desktop.FindAll([System.Windows.Automation.TreeScope]::Children, $condition)

Write-Host "Found total windows:" $windows.Count
foreach ($win in $windows) {
    $name = $win.Current.Name
    if ($name -match 'Chrome|ChatGPT|Debug|Inspect|Allow|Google') {
        Write-Host "WINDOW: $name"
        $btnCond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ControlTypeProperty, [System.Windows.Automation.ControlType]::Button)
        $btns = $win.FindAll([System.Windows.Automation.TreeScope]::Descendants, $btnCond)
        foreach ($b in $btns) {
            Write-Host "   BUTTON: $($b.Current.Name)"
        }
    }
}
