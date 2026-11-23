# plan-approval.ps1: PostToolUse hook for ExitPlanMode.
# This hook records a submitted plan as waiting: it writes chats/<chat>/plan-pending and logs one row in changes.jsonl.
# It never writes plan-approved, because Claude Code returns the same approved result whether Rahul clicked the card
# or the plan approved itself in auto or bypass mode. permission-words.ps1 turns plan-pending into plan-approved
# when Rahul types "plan approved".
# It never blocks: it prints nothing and always exits 0.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

try {
    $in = Read-HookInput
    if (-not $in) { exit 0 }
    if ([string]$in.hook_event_name -ne 'PostToolUse') { exit 0 }
    if ([string]$in.tool_name -ne 'ExitPlanMode') { exit 0 }
    # Only the main session uses plan mode; a call from a worker, or from the headless idle wrap-up, writes nothing.
    if ($in.agent_id) { exit 0 }
    if ($env:IDLE_WRAPUP_SESSION) { exit 0 }

    $sessionId = Get-HookSessionId $in
    if (-not $sessionId) { exit 0 }
    $dir = Get-ChatDir $sessionId
    if (-not $dir) { exit 0 }
    # From here every exit leaves one row in hook-events.jsonl, so a run that did nothing can be told from a run that never started.
    $script:PlanDir = $dir

    # A string result or a result marked as an error is a rejection, never an approval.
    $result = $in.tool_response
    $plan = $null
    $planFile = ''
    if ($result -and $result -isnot [string]) {
        if ($result.is_error -or $result.error) {
            Add-HookEvent $dir ([ordered]@{ time = (Get-NowText); hook = 'plan-approval'; event = 'plan-approval ran'; outcome = 'result is error' })
            exit 0
        }
        if ($result.isAgent -eq $true) {
            Add-HookEvent $dir ([ordered]@{ time = (Get-NowText); hook = 'plan-approval'; event = 'plan-approval ran'; outcome = 'result is worker report' })
            exit 0
        }
        $plan = $result.plan
        if ($result.filePath) { $planFile = [string]$result.filePath }
    }
    if ($null -eq $plan -and $in.plan) { $plan = $in.plan }

    if ($plan -isnot [string] -or -not $plan.Trim()) {
        # An approved call that carried no readable plan: record the shape of the result so the live check can see why.
        $shape = if ($null -eq $result) { 'none' } elseif ($result -is [string]) { 'text' } else { 'object with ' + (($result.PSObject.Properties.Name) -join ', ') }
        Add-HookEvent $dir ([ordered]@{ time = (Get-NowText); hook = 'plan-approval'; event = 'no plan in result'; tool_response = $shape })
        exit 0
    }

    $sha = [System.Security.Cryptography.SHA256]::Create()
    $hash = ([System.BitConverter]::ToString($sha.ComputeHash($Utf8.GetBytes($plan))) -replace '-', '').ToLowerInvariant()

    $now = Get-NowText
    Write-PlanPending $dir ([ordered]@{
        time        = $now
        session_id  = $sessionId
        plan_file   = $planFile
        plan_sha256 = $hash
        source      = 'ExitPlanMode PostToolUse, waiting for Rahul to type plan approved'
    })
    Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $now; tool = 'ExitPlanMode'; description = 'plan submitted, plan-pending written, waiting for Rahul to type plan approved' })
    Add-HookEvent $dir ([ordered]@{ time = $now; hook = 'plan-approval'; event = 'plan-approval ran'; outcome = 'plan-pending written' })
} catch {
    if ($script:PlanDir) { try { Add-HookEvent $script:PlanDir ([ordered]@{ time = (Get-NowText); hook = 'plan-approval'; event = 'plan-approval ran'; outcome = 'error: ' + $_.Exception.Message }) } catch {} }
}
exit 0
