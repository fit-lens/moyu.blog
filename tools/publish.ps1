# Publish the static site to fit-lens/moyu.blog via the GitHub REST API.
# Usage: pwsh -File tools/publish.ps1
$ErrorActionPreference = 'Stop'
if ($PSScriptRoot) { $root = Split-Path -Parent $PSScriptRoot } else { $root = (Get-Location).Path }
$token = (Get-Content -Raw (Join-Path $env:TEMP 'gh_token.txt')).Trim()
$owner = 'fit-lens'
$repo = 'moyu.blog'
$api = "https://api.github.com/repos/$owner/$repo"

function Invoke-GitHub {
    param([string]$Method, [string]$Url, [object]$Body)
    $headers = @{
        Authorization = "token $token"
        Accept        = 'application/vnd.github+json'
        'User-Agent'  = 'moyu-blog-publisher'
    }
    $params = @{ Uri = $Url; Method = $Method; Headers = $headers; TimeoutSec = 180 }
    if ($null -ne $Body) {
        $json = $Body | ConvertTo-Json -Depth 10 -Compress
        $params['Body'] = [System.Text.Encoding]::UTF8.GetBytes($json)
        $params['ContentType'] = 'application/json; charset=utf-8'
    }
    Invoke-RestMethod @params
}

function Read-RepoTree {
    try {
        $tree = Invoke-GitHub -Method GET -Url "$api/git/trees/main?recursive=1"
        return $tree.tree
    } catch {
        return @()
    }
}

$files = Get-ChildItem -Path $root -Recurse -File | Where-Object {
    $_.FullName -notmatch '\\shots\\' -and
    $_.FullName -notmatch '__pycache__' -and
    $_.FullName -notmatch '\\\.git\\' -and
    $_.Name -ne '.github-auth.json'
} | Sort-Object FullName

$known = @{}
foreach ($item in Read-RepoTree) { $known[$item.path] = $item.sha }

# 1. Bootstrap the empty repository with the first file (Contents API).
if ($known.Count -eq 0) {
    $first = $files | Where-Object { $_.Name -eq 'README.md' } | Select-Object -First 1
    $rel = $first.FullName.Substring($root.Length + 1).Replace('\', '/')
    $b64 = [Convert]::ToBase64String([System.IO.File]::ReadAllBytes($first.FullName))
    $res = Invoke-GitHub -Method PUT -Url "$api/contents/$rel" -Body @{
        message = 'chore: 初始化墨屿博客仓库'
        content = $b64
        branch  = 'main'
    }
    Write-Host ("bootstrap commit " + $res.commit.sha.Substring(0, 7))
    $known[$rel] = $res.content.sha
}

$head = Invoke-GitHub -Method GET -Url "$api/git/ref/heads/main"
$baseCommit = $head.object.sha
$baseTree = (Invoke-GitHub -Method GET -Url "$api/git/commits/$baseCommit").tree.sha

$entries = New-Object System.Collections.ArrayList
foreach ($file in $files) {
    $rel = $file.FullName.Substring($root.Length + 1).Replace('\', '/')
    $bytes = [System.IO.File]::ReadAllBytes($file.FullName)
    $header = [System.Text.Encoding]::UTF8.GetBytes("blob $($bytes.Length)`0")
    $combined = New-Object byte[] ($header.Length + $bytes.Length)
    [System.Array]::Copy($header, 0, $combined, 0, $header.Length)
    [System.Array]::Copy($bytes, 0, $combined, $header.Length, $bytes.Length)
    $sha1 = [System.BitConverter]::ToString(
        [System.Security.Cryptography.SHA1]::Create().ComputeHash($combined)
    ).Replace('-', '').ToLower()
    if ($known.ContainsKey($rel) -and $known[$rel] -eq $sha1) {
        Write-Host "unchanged $rel"
        continue
    }
    $blob = Invoke-GitHub -Method POST -Url "$api/git/blobs" -Body @{
        content  = [Convert]::ToBase64String($bytes)
        encoding = 'base64'
    }
    [void]$entries.Add(@{ path = $rel; mode = '100644'; type = 'blob'; sha = $blob.sha })
    Write-Host ("uploaded  $rel  -> " + $blob.sha.Substring(0, 7))
}

if ($entries.Count -eq 0) {
    Write-Host 'nothing to publish'
    exit 0
}

$tree = Invoke-GitHub -Method POST -Url "$api/git/trees" -Body @{
    base_tree = $baseTree
    tree      = @($entries)
}
$message = "feat: 发布墨屿 MOYU 个人博客`n`n三套主题（科技 / 古风 / 简约）· 首页与 6 篇文章 · 响应式布局 · GitHub Pages 托管"
$commit = Invoke-GitHub -Method POST -Url "$api/git/commits" -Body @{
    message = $message
    tree    = $tree.sha
    parents = @($baseCommit)
}
Invoke-GitHub -Method PATCH -Url "$api/git/refs/heads/main" -Body @{ sha = $commit.sha } | Out-Null
Write-Host ("pushed commit " + $commit.sha + " (" + $entries.Count + " files)")
