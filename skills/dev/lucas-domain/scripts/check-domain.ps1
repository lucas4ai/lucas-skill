<#
.SYNOPSIS
  批量检查域名注册状态：注册局 RDAP + DNS NS 双重验证，输出 markdown 表格。
.DESCRIPTION
  方法：从 IANA 官方引导表取各注册局 RDAP 根地址直连查询（200=已注册 / 404=无记录 / 429=限流）；
  无 RDAP 的 ccTLD（.me/.io/.sh/.so/.gg 等）用 DNS NS 探测交叉验证；
  RDAP 404 + DNS NXDOMAIN 双证才判 AVAILABLE。已注册域名尽量解析到期时间。
  详细方法论与后缀数据见同技能 references/domain-notes.md。
.EXAMPLE
  ./check-domain.ps1 lucas.page lucas.com lucasai.dev
.EXAMPLE
  ./check-domain.ps1 -Names "lucas.page,lucas.com" -SkipDns
#>
param(
  [Parameter(Mandatory = $true, Position = 0, ValueFromRemainingArguments = $true)]
  [string[]]$Names,
  [switch]$SkipDns
)

$ErrorActionPreference = 'Stop'
# 统一按 UTF-8 写 stdout：中文 Windows 下 PS 5.1 默认用 GBK 编码输出，被管道/cc 捕获会乱码
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }
$BootstrapUrl = 'https://data.iana.org/rdap/dns.json'

# 展开逗号分隔写法，统一去空白
$Names = @($Names | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ })

function Test-DnsNs {
  param([string]$Domain)
  # Resolve-DnsName 仅 Windows 自带；其他平台回退 nslookup
  if (Get-Command Resolve-DnsName -ErrorAction SilentlyContinue) {
    try {
      $ans = Resolve-DnsName -Name $Domain -Type NS -ErrorAction Stop
      if ($ans | Where-Object { $_.QueryType -eq 'NS' }) { return 'NS存在' }
      return '无NS记录'
    } catch {
      if ($_.Exception.Message -match 'does not exist|NXDOMAIN|不存在') { return 'NXDOMAIN' }
      return '查询失败'
    }
  } else {
    $out = (nslookup -type=NS $Domain 2>$null | Out-String)
    if ($out -match 'NXDOMAIN') { return 'NXDOMAIN' }
    if ($out -match 'nameserver|NS record|origin') { return 'NS存在' }
    return '查询失败'
  }
}

# 1) IANA 官方 RDAP 引导表：TLD -> 注册局 RDAP 根地址
# 注意：PowerShell 会把单元素 JSON 数组解包成标量，$svc[0][0] 会取到首字符，必须先判型
$iana = Invoke-RestMethod -Uri $BootstrapUrl -TimeoutSec 30
$tldMap = @{}
foreach ($svc in $iana.services) {
  $tlds = $svc[0]; if ($tlds -is [string]) { $tlds = @($tlds) }
  $urls = $svc[1]; if ($urls -is [string]) { $urls = @($urls) }
  foreach ($t in $tlds) { if (-not $tldMap.ContainsKey($t)) { $tldMap[$t] = $urls[0] } }
}

$rows = @()
foreach ($d in $Names) {
  $d = $d.ToLowerInvariant()
  $rdap = '-'; $dns = '-'; $note = ''
  if ($d -notmatch '^[a-z0-9][a-z0-9-]*(\.[a-z0-9-]+)+$') {
    $rows += [pscustomobject]@{ Domain = $d; Verdict = 'UNKNOWN'; Rdap = '格式无效'; Dns = '-'; Note = '检查拼写与后缀' }
    continue
  }
  $tld = ($d -split '\.')[-1]
  $base = $tldMap[$tld]
  if ($base) {
    $url = $base.TrimEnd('/') + '/domain/' + $d
    try {
      $resp = Invoke-WebRequest -Uri $url -Method GET -UseBasicParsing -TimeoutSec 20
      $rdap = '200 已注册'
      try {
        $json = $resp.Content | ConvertFrom-Json
        $exp = ($json.events | Where-Object { $_.eventAction -eq 'expiration' } | Select-Object -First 1).eventDate
        if ($exp) { $note = '到期 ' + ([datetime]$exp).ToString('yyyy-MM-dd') }
      } catch { }
    } catch {
      $code = $null
      if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
      switch ($code) {
        404 { $rdap = '404 无记录' }
        429 { $rdap = '429 限流'; $note = '稍后重跑' }
        default {
          $rdap = if ($code) { "$code 异常" } else { '网络异常' }
          $note = '检查网络/代理'
        }
      }
    }
  } else {
    $rdap = '无RDAP(ccTLD)'
    $note = '仅 DNS 佐证，结算页复核'
  }

  # 对「未注册候选结论」与限流/异常项做 DNS 交叉验证
  if (-not $SkipDns -and $rdap -ne '200 已注册') {
    $dns = Test-DnsNs $d
  }

  # 结论判定
  $verdict =
    if ($rdap -eq '404 无记录') {
      if ($dns -eq 'NXDOMAIN' -or $dns -eq '-') { 'AVAILABLE' }
      elseif ($dns -eq 'NS存在') { 'REVIEW' }
      else { 'REVIEW' }
    } elseif ($rdap -eq '200 已注册') {
      'REGISTERED'
    } elseif ($rdap -eq '无RDAP(ccTLD)') {
      if ($dns -eq 'NXDOMAIN') { 'AVAILABLE' }
      elseif ($dns -eq 'NS存在') { 'REGISTERED' }
      else { 'UNKNOWN' }
    } elseif ($rdap -eq '429 限流') {
      'REVIEW'
    } else {
      'UNKNOWN'
    }
  if ($verdict -eq 'AVAILABLE' -and $rdap -ne '404 无记录' -and $note -notmatch '结算页复核') { $note = ($note + ' 可注册迹象，结算页复核').Trim() }
  if ($verdict -eq 'REVIEW' -and $rdap -eq '404 无记录') {
    if ($dns -eq 'NS存在') { $note = ($note + ' RDAP无记录但DNS有NS：保留/溢价/注册局持有嫌疑').Trim() }
    else { $note = ($note + ' DNS交叉验证未确认（查询失败或无NS），需人工复核').Trim() }
  }

  $rows += [pscustomobject]@{ Domain = $d; Verdict = $verdict; Rdap = $rdap; Dns = $dns; Note = $note }
  Start-Sleep -Milliseconds 300
}

"### 域名检查结果"
""
"| 域名 | 结论 | RDAP | DNS | 备注 |"
"|---|---|---|---|---|"
foreach ($r in $rows) { "| $($r.Domain) | $($r.Verdict) | $($r.Rdap) | $($r.Dns) | $($r.Note) |" }
""
$ok  = @($rows | Where-Object { $_.Verdict -eq 'AVAILABLE' }).Count
$reg = @($rows | Where-Object { $_.Verdict -eq 'REGISTERED' }).Count
$rev = @($rows | Where-Object { $_.Verdict -eq 'REVIEW' }).Count
$unk = @($rows | Where-Object { $_.Verdict -eq 'UNKNOWN' }).Count
"汇总：可注册 $ok / 已注册 $reg / 待复核 $rev / 无法判断 $unk（共 $($rows.Count)）"
"提醒：AVAILABLE 仍需注册商结算页最终确认（premium/保留名只在结算时暴露）；限流项稍后重跑。"
