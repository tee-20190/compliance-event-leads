# Registers the daily logger task. StartWhenAvailable = catches up if the PC was off at 09:00.
# EXIT PATH: Unregister-ScheduledTask -TaskName "ComplianceLeadLoggers" -Confirm:$false
$script = Join-Path (Split-Path -Parent $MyInvocation.MyCommand.Path) "run_loggers.ps1"
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$script`""
$trigger = New-ScheduledTaskTrigger -Daily -At 09:00
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopOnIdleEnd -ExecutionTimeLimit (New-TimeSpan -Minutes 20)
Register-ScheduledTask -TaskName "ComplianceLeadLoggers" -Action $action -Trigger $trigger -Settings $settings -Description "BackflowLeads F1 + C6 daily first-seen/status-change loggers (NYC Open Data)" -Force
