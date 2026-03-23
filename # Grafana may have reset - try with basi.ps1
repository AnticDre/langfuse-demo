# Grafana may have reset - try with basic auth and check
$pair = "admin:Off1cer_dibble!!"
$bytes = [System.Text.Encoding]::ASCII.GetBytes($pair)
$base64 = [System.Convert]::ToBase64String($bytes)
$headers = @{Authorization = "Basic $base64"; "X-Grafana-Org-Id" = "1"}
try { $r = Invoke-WebRequest -Uri "http://localhost:3001/api/datasources" -Headers $headers -UseBasicParsing; Write-Host $r.Content } catch { Write-Host $_.Exception.Message; Write-Host $_.Exception.Response.StatusCode }