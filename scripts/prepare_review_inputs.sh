#!/usr/bin/env bash
set -euo pipefail
mkdir -p tmp

git add -A
git diff --cached > tmp/git_diff.txt || true
git reset > /dev/null 2>&1 || true
echo "Note: staging area has been reset after capturing diff."

if command -v dotnet >/dev/null 2>&1; then
  dotnet test > tmp/test_results.txt 2>&1 || true
else
  echo "dotnet command not found. Test not executed." > tmp/test_results.txt
fi

# Chi khop tu khoa credential khi di kem gia tri that (key=value), khong khop khi
# tu khoa chi duoc nhac ten trong van ban chinh sach/tai lieu.
VALUE_LEAK_PATTERN='(Password=[A-Za-z0-9][^[:space:]|\\]{2,}|User ID=[A-Za-z0-9][^[:space:]|\\]{2,}|api[_-]?key[ \t]*[:=][ \t]*['"'"'"]?[A-Za-z0-9_-]{8,}|SECRET[ \t]*[:=][ \t]*['"'"'"]?[A-Za-z0-9][^[:space:]|\\]{7,}|HULFT_PASSWORD[ \t]*[:=][ \t]*[A-Za-z0-9][^[:space:]|\\]{2,}|-----BEGIN[ A-Z]*PRIVATE KEY-----)'
if grep -E -i "$VALUE_LEAK_PATTERN" tmp/git_diff.txt tmp/test_results.txt >/dev/null 2>&1; then
  echo "ERROR: Potential real secret value detected in review inputs." >&2
  echo "Review tmp/git_diff.txt and tmp/test_results.txt manually before calling external APIs." >&2
  exit 2
fi

# Chi co y nghia voi tmp/git_diff.txt: bao dong khi co file nguy hiem thuc su duoc
# them/sua trong Git (dong tieu de diff), khong phai khi ten file chi duoc nhac trong van ban.
DANGEROUS_PATH_PATTERN='(\.env(\.|$)|\.pfx$|\.pem$|\.p12$|\.lic$|(^|/)secrets/)'
while IFS= read -r line; do
  if [[ "$line" =~ ^diff\ --git\ a/([^[:space:]]+)\ b/([^[:space:]]+) ]]; then
    path1="${BASH_REMATCH[1]}"
    path2="${BASH_REMATCH[2]}"
    if [[ "$path1" =~ $DANGEROUS_PATH_PATTERN ]] || [[ "$path2" =~ $DANGEROUS_PATH_PATTERN ]]; then
      echo "ERROR: Dangerous file path added/changed in git diff: $line" >&2
      exit 2
    fi
  fi
done < tmp/git_diff.txt

echo "Review inputs prepared: tmp/git_diff.txt, tmp/test_results.txt"
