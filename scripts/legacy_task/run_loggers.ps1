# Daily runner for F1 + C6 first-seen loggers. Registered as scheduled task "ComplianceLeadLoggers".
# Writes/clears logs\STALE_WARNING.txt when >36h pass without a successful run (GPT Turn 8 §6).
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$logsDir = Join-Path (Split-Path -Parent $dir) "logs"
$log = Join-Path $logsDir "run_log.txt"
$py = "C:\Users\15516\AppData\Local\Python\bin\python.exe"
if (-not (Test-Path $py)) { $py = "python" }
foreach ($s in @("logger_f1.py", "logger_c6.py")) {
    try {
        $out = & $py (Join-Path $dir $s) 2>&1
        Add-Content -Path $log -Value $out
    } catch {
        Add-Content -Path $log -Value "[error] $s $(Get-Date -Format o) $_"
    }
}
# stale check from heartbeat.csv (last ok run per file)
$hb = Join-Path $logsDir "heartbeat.csv"
$stale = Join-Path $logsDir "STALE_WARNING.txt"
if (Test-Path $hb) {
    $lastOk = Import-Csv $hb | Where-Object { $_.exit_status -eq "ok" } |
        ForEach-Object { [datetime]$_.run_ended } | Sort-Object | Select-Object -Last 1
    if ($lastOk -and ((Get-Date).ToUniversalTime() - $lastOk.ToUniversalTime()).TotalHours -gt 36) {
        Set-Content -Path $stale -Value "Last successful logger run: $lastOk (>36h ago). Check run_log.txt / heartbeat.csv."
    } elseif (Test-Path $stale) {
        Remove-Item $stale
    }
}
