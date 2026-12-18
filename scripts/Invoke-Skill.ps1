<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-charter-capital-increase.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-charter-capital-increase'
)

$ErrorActionPreference = 'Stop'
$SkillId = '007'
$SkillSlug = 'ent-charter-capital-increase'
$RepoUrl = 'https://github.com/vbc-official/ent-charter-capital-increase.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin vốn hiện tại và vốn tăng thêm'; Detail = 'Mức vốn điều lệ hiện tại, số vốn dự kiến tăng thêm và tổng vốn điều lệ mới sau khi tăng.' },
    @{ Field = 'Hình thức tăng vốn'; Detail = 'Tăng vốn góp của chủ sở hữu/thành viên hiện hữu, tiếp nhận thành viên mới, hoặc chào bán cổ phần (riêng lẻ/cổ đông hiện hữu).' },
    @{ Field = 'Chứng từ góp vốn thực tế'; Detail = 'Ủy nhiệm chi/giấy báo có của ngân hàng (hoặc biên bản định giá tài sản nếu góp bằng tài sản) chứng minh vốn đã vào công ty.' },
    @{ Field = 'Cơ cấu sở hữu sau tăng vốn'; Detail = 'Tỷ lệ phần vốn góp/số lượng cổ phần mới của từng thành viên, cổ đông.' }
)
$Checklist = @(
    'Nghị quyết/Quyết định và Biên bản họp thông qua phương án tăng vốn điều lệ.',
    'Thông báo thay đổi nội dung đăng ký doanh nghiệp và Danh sách thành viên/cổ đông cập nhật.',
    'Hướng dẫn nội dung chuyển khoản và bộ chứng từ chứng minh đã góp đủ vốn.',
    'Checklist cập nhật Sổ thành viên/cổ đông và rà soát bậc lệ phí môn bài.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
