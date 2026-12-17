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

function Invoke-GhWithRetry {
    param(
        [string]$GhExe,
        [string[]]$Arguments,
        [int]$MaxAttempts = 3,
        [int]$BaseDelaySec = 5
    )
    $lastOut = ""
    $lastCode = 1
    for ($attempt = 1; $attempt -le $MaxAttempts; $attempt++) {
        $lastOut = (& $GhExe @Arguments 2>&1 | Out-String).Trim()
        $lastCode = $LASTEXITCODE
        if ($lastCode -eq 0) {
            return @{ Ok = $true; Output = $lastOut; ExitCode = 0; Attempts = $attempt }
        }
        if ($attempt -lt $MaxAttempts) {
            Write-Log "WARN: gh attempt $attempt/$MaxAttempts failed (exit $lastCode): $lastOut; retrying in $($BaseDelaySec * $attempt)s..."
            Start-Sleep -Seconds ($BaseDelaySec * $attempt)
        }
    }
    return @{ Ok = $false; Output = $lastOut; ExitCode = $lastCode; Attempts = $MaxAttempts }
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
        $listRes = Invoke-GhWithRetry -GhExe $gh -Arguments @("run", "list", "-R", $Repo, "--workflow", "watch-official.yml", "--limit", "10", "--json", "status")
        if ($listRes.Ok -and $listRes.Output.StartsWith("[")) {
            $runs = $listRes.Output | ConvertFrom-Json
            $pending = @($runs | Where-Object { $_.status -in @("queued", "pending", "waiting") }).Count
            if ($pending -gt 0) {
                Write-Log "SKIP: watch-official.yml already has $pending queued/pending run(s)."
                exit 0
            }
        }
        $dispRes = Invoke-GhWithRetry -GhExe $gh -Arguments @("workflow", "run", "watch-official.yml", "-R", $Repo, "--ref", "main")
        if (-not $dispRes.Ok) {
            throw "gh workflow run failed after $($dispRes.Attempts) attempts (exit $($dispRes.ExitCode)): $($dispRes.Output)"
        }
        Write-Log "OK: dispatched watch-official.yml (attempt $($dispRes.Attempts)) -> $($dispRes.Output)"
    }
    elseif ($Mode -eq "step2-daily") {
        $dispRes = Invoke-GhWithRetry -GhExe $gh -Arguments @(
            "workflow", "run", "track-sjtu-sync.yml", "-R", $Repo, "--ref", "main",
            "-f", "trigger_reason=daily_full_audit", "-f", "skip_full_diff=false"
        )
        if (-not $dispRes.Ok) {
            throw "gh workflow run failed after $($dispRes.Attempts) attempts (exit $($dispRes.ExitCode)): $($dispRes.Output)"
        }
        Write-Log "OK: dispatched track-sjtu-sync.yml (daily_full_audit, attempt $($dispRes.Attempts)) -> $($dispRes.Output)"
    }
}
catch {
    Write-Log "ERROR: $($_.Exception.Message)"
    exit 1
}
