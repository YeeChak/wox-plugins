[CmdletBinding()]
param(
    [switch]$Install,
    [string]$PluginDirectory = (Join-Path $HOME '.wox/wox-user/plugins')
)
$ErrorActionPreference = 'Stop'
$workspace = Join-Path $PSScriptRoot '../rust'
Push-Location $workspace
try {
    cargo build --workspace --locked --target wasm32-wasip1 --release
    if ($LASTEXITCODE -ne 0) { throw "Cargo build failed ($LASTEXITCODE)" }
    $metadata = cargo metadata --format-version 1 --no-deps | ConvertFrom-Json
    if ($LASTEXITCODE -ne 0) { throw 'Cannot locate Cargo target directory' }
    $release = Join-Path $metadata.target_directory 'wasm32-wasip1/release'
    $out = Join-Path $metadata.target_directory 'packages'
    New-Item -ItemType Directory -Path $out -Force | Out-Null
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    foreach ($name in 'Memos','RaindropIO') {
        $crate = if ($name -eq 'Memos') { 'memos' } else { 'raindrop' }
        $manifest = (Resolve-Path "crates/wox-plugin-$crate/plugin.json").Path
        $info = Get-Content -Raw -Encoding UTF8 -LiteralPath $manifest | ConvertFrom-Json
        $entry = "wox_plugin_$crate.wasm"
        if ($info.Entry -cne $entry -or $info.Runtime -cne 'WASM') { throw "Invalid manifest for $crate" }
        $wasm = Join-Path $release $entry
        $archive = Join-Path $out "Wox.Plugin.$name@$($info.Version).wox"
        $stream = [IO.File]::Create($archive)
        try {
            $zip = [IO.Compression.ZipArchive]::new($stream, 'Create')
            try {
                [IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $manifest, 'plugin.json') | Out-Null
                [IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $wasm, $entry) | Out-Null
            } finally { $zip.Dispose() }
        } finally { $stream.Dispose() }
        $check = [IO.Compression.ZipFile]::OpenRead($archive)
        try {
            if ($check.Entries.Count -ne 2 -or $check.GetEntry($entry).Length -ne (Get-Item $wasm).Length -or
                $check.GetEntry('plugin.json').Length -ne (Get-Item $manifest).Length) { throw "Invalid archive $archive" }
        } finally { $check.Dispose() }
        Write-Output $archive
        $latest = Join-Path $out "Wox.Plugin.$name.wox"
        Copy-Item -LiteralPath $archive -Destination $latest -Force
        Write-Output $latest
        if ($Install) {
            $folder = "$([guid]$info.Id)@$([version]$info.Version)"
            $dest = Join-Path $PluginDirectory $folder
            $old = Join-Path $PluginDirectory "single-file/Wox.Plugin.$name.js"
            $backup = "$old.disabled"
            if ((Test-Path -LiteralPath $old) -and (Test-Path -LiteralPath $backup)) { throw "Existing backup $backup" }
            New-Item -ItemType Directory -Path $dest -Force | Out-Null
            Copy-Item -LiteralPath $wasm -Destination $dest -Force
            $disabled = $false
            try {
                if (Test-Path -LiteralPath $old) {
                    Move-Item -LiteralPath $old -Destination $backup
                    $disabled = $true
                }
                Copy-Item -LiteralPath $manifest -Destination $dest -Force
            } catch {
                if ($disabled) { Move-Item -LiteralPath $backup -Destination $old }
                throw
            }
            Write-Output "Installed $dest. Restart Wox to reload."
        }
    }
} finally { Pop-Location }

