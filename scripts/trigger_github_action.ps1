param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("step1", "step2-daily")]
    [string]$Mode
)

$ErrorActionPreference = "Stop"
$Repo = "czydyy/pytorch-mirror-monitor"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$LogDir = Join-Path $ProjectRoot "logs"
$LogFile = Join-Path $LogDir "scheduler.log"

if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
}

function Write-Log([string]$Message) {
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $LogFile -Value "[$ts] [$Mode] $Message" -Encoding UTF8
    # Keep log file compact (last 500 lines)
    if ((Test-Path $LogFile) -and (Get-Item $LogFile).Length -gt 200KB) {
        $tail = Get-Content -Path $LogFile -Tail 500
        Set-Content -Path $LogFile -Value $tail -Encoding UTF8
    }
}

try {
    $ghCmd = Get-Command gh -ErrorAction SilentlyContinue
    if (-not $ghCmd) {
        throw "gh CLI not found in PATH"
    }
    $gh = $ghCmd.Source

    # Inherit Windows system proxy if configured and env vars are not set
    if (-not $env:HTTPS_PROXY) {
        $inet = Get-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" -ErrorAction SilentlyContinue
        if ($inet -and $inet.ProxyEnable -eq 1 -and $inet.ProxyServer) {
            $proxy = $inet.ProxyServer
            if ($proxy -notmatch "^https?://") {
                $proxy = "http://$proxy"
            }
            $env:HTTPS_PROXY = $proxy
            $env:HTTP_PROXY = $proxy
        }
    }

    if ($Mode -eq "step1") {
        $runsJson = (& $gh run list -R $Repo --workflow watch-official.yml --limit 10 --json status 2>&1 | Out-String)
        if ($LASTEXITCODE -eq 0 -and $runsJson.Trim().StartsWith("[")) {
            $runs = $runsJson | ConvertFrom-Json
            $pending = @($runs | Where-Object { $_.status -in @("queued", "pending", "waiting") }).Count
            if ($pending -gt 0) {
                Write-Log "SKIP: watch-official.yml already has $pending queued/pending run(s)."
                exit 0
            }
        }
        $out = (& $gh workflow run watch-official.yml -R $Repo --ref main 2>&1 | Out-String).Trim()
        if ($LASTEXITCODE -ne 0) {
            throw "gh workflow run failed (exit $LASTEXITCODE): $out"
        }
        Write-Log "OK: dispatched watch-official.yml -> $out"
    }
    elseif ($Mode -eq "step2-daily") {
        $out = (& $gh workflow run track-sjtu-sync.yml -R $Repo --ref main -f trigger_reason=daily_full_audit -f skip_full_diff=false 2>&1 | Out-String).Trim()
        if ($LASTEXITCODE -ne 0) {
            throw "gh workflow run failed (exit $LASTEXITCODE): $out"
        }
        Write-Log "OK: dispatched track-sjtu-sync.yml (daily_full_audit) -> $out"
    }
}
catch {
    Write-Log "ERROR: $($_.Exception.Message)"
    exit 1
}
