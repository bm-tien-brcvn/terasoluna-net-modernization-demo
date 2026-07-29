[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

New-Item -ItemType Directory -Force -Path tmp | Out-Null
git add -A
try { git diff --cached | Out-File -Encoding utf8 tmp/git_diff.txt } catch { "git diff failed" | Out-File -Encoding utf8 tmp/git_diff.txt }
git reset | Out-Null
Write-Host "Note: staging area has been reset after capturing diff."

if (Get-Command dotnet -ErrorAction SilentlyContinue) {
    try { dotnet test *>&1 | Out-File -Encoding utf8 tmp/test_results.txt } catch { $_ | Out-File -Encoding utf8 tmp/test_results.txt }
} else {
    "dotnet command not found. Test not executed." | Out-File -Encoding utf8 tmp/test_results.txt
}

# Chi khop tu khoa credential khi di kem gia tri that (key=value), khong khop khi
# tu khoa chi duoc nhac ten trong van ban chinh sach/tai lieu. Lop ky tu gia tri
# loai tru "|" va "\" de khong tu khop vao chinh ma nguon regex cua cac script review.
$valueLeakPattern = '(Password=[A-Za-z0-9][^\s|\\]{2,}|User ID=[A-Za-z0-9][^\s|\\]{2,}|api[_-]?key[ \t]*[:=][ \t]*[''"]?[A-Za-z0-9_\-]{8,}|SECRET[ \t]*[:=][ \t]*[''"]?[A-Za-z0-9][^\s|\\]{7,}|HULFT_PASSWORD[ \t]*[:=][ \t]*[A-Za-z0-9][^\s|\\]{2,}|-----BEGIN[ A-Z]*PRIVATE KEY-----)'
$content = (Get-Content tmp/git_diff.txt, tmp/test_results.txt -Raw)
if ($content -match $valueLeakPattern) {
    Write-Error "Potential real secret value detected in review inputs. Review manually before calling external APIs."
    exit 2
}

# Chi co y nghia voi tmp/git_diff.txt: bao dong khi co file nguy hiem thuc su duoc
# them/sua trong Git (dong tieu de diff), khong phai khi ten file chi duoc nhac trong van ban.
$dangerousPathPattern = '(\.env(\.|$)|\.pfx$|\.pem$|\.p12$|\.lic$|(^|/)secrets/)'
foreach ($line in (Get-Content tmp/git_diff.txt)) {
    if ($line -match '^diff --git a/(\S+) b/(\S+)') {
        $path1 = $matches[1]
        $path2 = $matches[2]
        if ($path1 -match $dangerousPathPattern -or $path2 -match $dangerousPathPattern) {
            Write-Error "Dangerous file path added/changed in git diff: $line"
            exit 2
        }
    }
}

Write-Host "Review inputs prepared: tmp/git_diff.txt, tmp/test_results.txt"
