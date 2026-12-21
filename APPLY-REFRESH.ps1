[CmdletBinding()]
param(
    [Parameter()][string]$RepoPath = (Get-Location).Path,
    [Parameter()][switch]$NoBackup
)

$ErrorActionPreference = 'Stop'
$packageRoot = (Resolve-Path -LiteralPath $PSScriptRoot).Path
$targetRoot = (Resolve-Path -LiteralPath $RepoPath).Path
$requiredPackageFiles = @(
    'README.md', 'SETUP.md', 'UPLOAD-GUIDE.fa.md', 'CHANGELOG.md', 'PACK-NOTES.md', 'README-MIGRATION.md', 'APPLY-REFRESH.ps1', '.gitignore',
    '.github/workflows/featured-movies.yml',
    '.github/workflows/live-profile-data.yml',
    '.github/workflows/metrics.yml',
    '.github/workflows/profile-health.yml',
    '.github/workflows/snake.yml',
    'assets/banner.svg', 'assets/footer.svg', 'assets/logo.svg', 'assets/live-dashboard.svg',
    'assets/stack.svg', 'assets/status.svg', 'assets/snake.svg', 'assets/snake-dark.svg',
    'assets/cards/arzpulse.svg', 'assets/cards/pysmarthome-pc.svg',
    'assets/cards/nodeforge.svg', 'assets/cards/shiraz-atlas.svg',
    'assets/cards/github-page-insights.svg', 'assets/cards/omniroute-manager.svg',
    'assets/cards/dual-ping-monitor.svg', 'assets/cards/imdb-showcase.svg',
    'assets/qr/bitcoin.svg', 'assets/qr/bnb.svg', 'assets/qr/ethereum.svg',
    'assets/qr/polygon.svg', 'assets/qr/solana.svg', 'assets/qr/ton.svg',
    'assets/qr/trc20-usdt.svg', 'assets/qr/tron.svg',
    'assets/posters/featured-tt12650854.webp', 'assets/posters/featured-tt31804612.webp',
    'assets/posters/featured-tt37536381.webp', 'assets/posters/featured-tt43749709.webp',
    'scripts/check_profile.py', 'scripts/commit_generated.py', 'scripts/generate_live_profile.py',
    'scripts/generate_qr.py', 'scripts/generate_visual_assets.py', 'scripts/refresh_blog_feed.py',
    'tests/test_commit_generated.py', 'tests/test_profile_generator.py', 'tests/test_refresh_blog_feed.py'
)
$legacyFiles = @('scripts/generate_snake.py', '.github/workflows/blog-posts.yml')

foreach ($relative in $requiredPackageFiles) {
    $source = Join-Path $packageRoot $relative
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) {
        throw "Package file missing: $relative. No files were copied."
    }
}

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupRoot = Join-Path $targetRoot (Join-Path '.profile-refresh-backup' $stamp)
$copied = 0

foreach ($relative in $requiredPackageFiles) {
    $source = Join-Path $packageRoot $relative
    $destination = Join-Path $targetRoot $relative
    $destinationDirectory = Split-Path -Parent $destination
    if (-not (Test-Path -LiteralPath $destinationDirectory -PathType Container)) {
        New-Item -ItemType Directory -Path $destinationDirectory -Force | Out-Null
    }

    if ((Test-Path -LiteralPath $destination -PathType Leaf) -and -not $NoBackup) {
        $backup = Join-Path $backupRoot $relative
        $backupDirectory = Split-Path -Parent $backup
        if (-not (Test-Path -LiteralPath $backupDirectory -PathType Container)) {
            New-Item -ItemType Directory -Path $backupDirectory -Force | Out-Null
        }
        Copy-Item -LiteralPath $destination -Destination $backup -Force
    }

    if ($relative -eq '.gitignore' -and (Test-Path -LiteralPath $destination -PathType Leaf)) {
        $currentRules = @([System.IO.File]::ReadAllLines($destination))
        $incomingRules = @([System.IO.File]::ReadAllLines($source))
        $missingRules = @($incomingRules | Where-Object { $_.Trim() -and ($currentRules -notcontains $_) })
        if ($missingRules.Count -gt 0) {
            $appendText = [Environment]::NewLine + ($missingRules -join [Environment]::NewLine) + [Environment]::NewLine
            [System.IO.File]::AppendAllText($destination, $appendText, (New-Object System.Text.UTF8Encoding($false)))
        }
    }
    else {
        Copy-Item -LiteralPath $source -Destination $destination -Force
    }
    Write-Host "Updated $relative" -ForegroundColor Cyan
    $copied++
}

foreach ($relative in $legacyFiles) {
    $destination = Join-Path $targetRoot $relative
    if (Test-Path -LiteralPath $destination -PathType Leaf) {
        if (-not $NoBackup) {
            $backup = Join-Path $backupRoot $relative
            $backupDirectory = Split-Path -Parent $backup
            if (-not (Test-Path -LiteralPath $backupDirectory -PathType Container)) {
                New-Item -ItemType Directory -Path $backupDirectory -Force | Out-Null
            }
            Copy-Item -LiteralPath $destination -Destination $backup -Force
        }
        Remove-Item -LiteralPath $destination -Force
        Write-Host "Removed obsolete file $relative" -ForegroundColor DarkYellow
    }
}

Write-Host "`nCopied $copied files into: $targetRoot" -ForegroundColor Green
if (-not $NoBackup) {
    Write-Host "Previous versions (where present) were backed up to: $backupRoot" -ForegroundColor DarkCyan
}

$oldCache = Join-Path $targetRoot 'scripts/__pycache__'
if (Test-Path -LiteralPath $oldCache -PathType Container) {
    Remove-Item -LiteralPath $oldCache -Recurse -Force
    Write-Host 'Removed generated Python bytecode cache.' -ForegroundColor DarkCyan
}

$validator = Join-Path $targetRoot 'scripts/check_profile.py'
if (Get-Command python -ErrorAction SilentlyContinue) {
    Push-Location $targetRoot
    try {
        Write-Host "`nRunning profile validation..." -ForegroundColor Yellow
        & python $validator
        if ($LASTEXITCODE -ne 0) {
            throw 'Profile validation failed. Review the errors before committing.'
        }
        Write-Host "`nRunning unit tests..." -ForegroundColor Yellow
        & python -m unittest discover -s tests -v
        if ($LASTEXITCODE -ne 0) {
            throw 'Profile generator tests failed. Review the errors before committing.'
        }
    }
    finally {
        Pop-Location
    }
}
else {
    Write-Warning 'Python was not found. Run the validation commands from UPLOAD-GUIDE.fa.md before committing.'
}

Write-Host "`nNext: review git diff, then commit and push the refreshed profile files. The helper does not push automatically." -ForegroundColor Green
