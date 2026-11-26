<#
.SYNOPSIS
    register_daemon.ps1 - Windows 11 ScheduledTask Zero-Touch Daemon Registrator
    Part of DevOps & Infrastructure Sage Toolkit (@linus)

.DESCRIPTION
    Registers Antigravity Mission Control as a zero-touch background task running at user logon.
    Uses native PowerShell ScheduledTask API (zero external dependencies, zero admin privilege required).
#>

[CmdletBinding()]
param (
    [Parameter(Mandatory = $false)]
    [ValidateSet('Register', 'Unregister', 'Status', 'Start', 'Stop')]
    [string]$Action = 'Register',

    [Parameter(Mandatory = $false)]
    [int]$Port = 8787
)

$TaskName = "Antigravity_MissionControl"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Resolve-Path (Join-Path $ScriptDir "..\..")
$ServerScript = Join-Path $RepoRoot "server\mission_control_server.mjs"

switch ($Action) {
    'Register' {
        Write-Host "[INFO] Registrazione ScheduledTask '$TaskName'..." -ForegroundColor Cyan
        $NodePath = (Get-Command node -ErrorAction SilentlyContinue).Source
        if (-not $NodePath) {
            Write-Error "Node.js non trovato nel PATH di sistema."
            exit 1
        }

        $ActionObj = New-ScheduledTaskAction -Execute $NodePath -Argument "`"$ServerScript`"" -WorkingDirectory "$RepoRoot"
        $TriggerObj = New-ScheduledTaskTrigger -AtLogOn
        $SettingsObj = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit 0 -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)

        Register-ScheduledTask -TaskName $TaskName -Action $ActionObj -Trigger $TriggerObj -Settings $SettingsObj -Force | Out-Null
        Write-Host "[OK] ScheduledTask '$TaskName' registrato con successo." -ForegroundColor Green
    }
    'Unregister' {
        Write-Host "[INFO] Rimozione ScheduledTask '$TaskName'..." -ForegroundColor Yellow
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
        Write-Host "[OK] ScheduledTask rimosso." -ForegroundColor Green
    }
    'Status' {
        Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue | Select-Object TaskName, State
    }
    'Start' {
        Start-ScheduledTask -TaskName $TaskName
        Write-Host "[OK] Task avviato." -ForegroundColor Green
    }
    'Stop' {
        Stop-ScheduledTask -TaskName $TaskName
        Write-Host "[OK] Task arrestato." -ForegroundColor Yellow
    }
}
