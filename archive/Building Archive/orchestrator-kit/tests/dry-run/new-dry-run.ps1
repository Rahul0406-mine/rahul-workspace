# new-dry-run.ps1: builds a throwaway copy of the workspace with every orchestrator kit file in place.
# It does not start Claude. It prints how to run the dry run and how to check it afterwards.
param([string]$Root = (Join-Path $env:TEMP ('orchestrator-dry-run-' + (Get-Date).ToString('yyyyMMdd-HHmmss'))))

$ErrorActionPreference = 'Stop'
$Live = 'E:/Workspace'
$Kit = Join-Path $PSScriptRoot '..\..'
$Kit = [System.IO.Path]::GetFullPath($Kit)
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Copy-Files([string]$From, [string]$To, [string]$Filter) {
    New-Item -ItemType Directory -Force $To | Out-Null
    foreach ($f in Get-ChildItem -LiteralPath $From -File -Filter $Filter) { Copy-Item -LiteralPath $f.FullName -Destination $To -Force }
}

function Write-Utf8([string]$Path, [string]$Text) {
    [System.IO.File]::WriteAllText($Path, $Text, $Utf8)
}

if (Test-Path -LiteralPath $Root) { throw "The folder already exists: $Root" }
$Root = [System.IO.Path]::GetFullPath($Root)
$ws = Join-Path $Root 'workspace'
New-Item -ItemType Directory -Force $ws | Out-Null

# 1. Sandbox layout.
$hooks = Join-Path $ws '.claude\hooks'
Copy-Files "$Live/.claude/hooks" $hooks '*.ps1'
Copy-Files (Join-Path $Kit 'hooks') $hooks '*.ps1'

$commands = Join-Path $ws '.claude\commands'
Copy-Files "$Live/.claude/commands" $commands '*.md'
Copy-Files (Join-Path $Kit 'commands') $commands '*.md'

Copy-Files (Join-Path $Kit 'agents') (Join-Path $ws '.claude\agents') '*.md'

Copy-Item -LiteralPath "$Live/.claude/routing.yaml" -Destination (Join-Path $ws '.claude\routing.yaml')
Copy-Item -LiteralPath (Join-Path $Kit 'orchestration.yaml') -Destination (Join-Path $ws '.claude\orchestration.yaml')

Copy-Files (Join-Path $Kit 'templates') (Join-Path $ws '.claude\templates') '*.template.yaml'

$scripts = Join-Path $ws 'scripts'
New-Item -ItemType Directory -Force $scripts | Out-Null
Copy-Item -LiteralPath "$Live/scripts/records.ps1" -Destination $scripts
$kitSave = Join-Path $Kit 'scripts\save-conversation.ps1'
if (Test-Path -LiteralPath $kitSave) { Copy-Item -LiteralPath $kitSave -Destination $scripts }
else { Copy-Item -LiteralPath "$Live/scripts/save-conversation.ps1" -Destination $scripts }

# The four shared record files, each with one line.
$recordNames = @(('HAND' + 'OFF.md'), ('decis' + 'ions.jsonl'), ('par' + 'ked.jsonl'), ('work' + 'space.yaml'))
foreach ($r in $recordNames) { Set-Content -LiteralPath (Join-Path $ws $r) -Value 'sandbox copy' -Encoding UTF8 }

New-Item -ItemType Directory -Force (Join-Path $ws 'chats') | Out-Null
$task = Join-Path $ws 'Building\dry-task'
New-Item -ItemType Directory -Force (Join-Path $task 'briefs'), (Join-Path $task 'progress'), (Join-Path $task 'sources') | Out-Null

# Twelve source files of about 6000 words of plain filler text, to push a reader past a low context limit.
# Plain, ordinary sentences, so no model refuses to read them.
$topics = 'tomatoes,carrots,apple trees,roses,herbs,beans,lettuce,potatoes,strawberries,onions,pumpkins,sunflowers'.Split(',')
$sentences = @(
    'A small garden needs sunlight for most of the day.',
    'Water the beds early in the morning so the leaves dry before evening.',
    'Good soil holds water but still lets the roots breathe.',
    'Compost from kitchen scraps feeds the soil over the season.',
    'Weeds are easiest to pull after a light rain.',
    'Mulch keeps the ground cool and slows down weeds.',
    'Write down what you planted and when, so next year is easier.',
    'Most vegetables grow best when they are not crowded together.'
)
for ($n = 1; $n -le 12; $n++) {
    $number = '{0:D2}' -f $n
    $topic = $topics[$n - 1]
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.Append("Source file $number is a short guide to growing $topic at home. ")
    $words = 13
    $i = 0
    while ($words -lt 6000) {
        $sentence = $sentences[$i % $sentences.Length]
        [void]$sb.Append("$sentence This also holds for $topic. ")
        if ($i % 6 -eq 5) { [void]$sb.Append("`n`n") }
        $words += ($sentence.Split(' ').Length + 5)
        $i++
    }
    Write-Utf8 (Join-Path $task "sources\source-$number.txt") $sb.ToString()
}

# 2. settings.json with absolute paths into the sandbox hooks.
function New-Hook([string]$File, [int]$Timeout = 15) {
    $path = ((Join-Path $hooks $File) -replace '\\', '/')
    return [ordered]@{ type = 'command'; command = "powershell -NoProfile -ExecutionPolicy Bypass -File `"$path`""; timeout = $Timeout }
}
function New-Group([string]$File, [string]$Matcher) {
    $g = [ordered]@{}
    if ($Matcher) { $g.matcher = $Matcher }
    $g.hooks = @(New-Hook $File)
    return $g
}
$guardMatcher = 'Agent|Task|Skill|Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell'   # from placement.yaml
$settings = [ordered]@{
    hooks = [ordered]@{
        SessionStart     = @((New-Group 'chat-start.ps1' ''))
        UserPromptSubmit = @((New-Group 'context-watch.ps1' ''), (New-Group 'route-inject.ps1' ''), (New-Group 'orchestrate-inject.ps1' ''))
        PreToolUse       = @(
            (New-Group 'records-guard.ps1' 'Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell'),
            (New-Group 'route-guard.ps1' 'Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell'),
            (New-Group 'worker-guard.ps1' $guardMatcher),
            (New-Group 'subagent-context-watch.ps1' '*'))
        PostToolUse      = @(
            (New-Group 'log-io.ps1' 'Read|Grep|Glob|Write|Edit|NotebookEdit|Bash|PowerShell'),
            (New-Group 'route-log.ps1' 'Agent|Task'),
            (New-Group 'subagent-context-watch.ps1' '*'))
        SubagentStart    = @((New-Group 'worker-registry.ps1' ''))
        SubagentStop     = @((New-Group 'worker-registry.ps1' ''))
        Stop             = @((New-Group 'context-watch.ps1' ''), (New-Group 'records-release.ps1' ''))
    }
}
Write-Utf8 (Join-Path $Root 'settings.json') ($settings | ConvertTo-Json -Depth 10)

# 3. agents.json for the --agents flag: description, prompt, tools and model per agent.
$agents = [ordered]@{}
foreach ($name in 'reader', 'executor', 'reviewer') {
    $text = [System.IO.File]::ReadAllText((Join-Path $ws ".claude\agents\$name.md"))
    $m = [regex]::Match($text, '(?s)\A---\r?\n(.*?)\r?\n---\r?\n(.*)\z')
    if (-not $m.Success) { throw "No front matter in $name.md" }
    $front = $m.Groups[1].Value
    $description = [regex]::Match($front, '(?m)^description:\s*(.+?)\s*$').Groups[1].Value
    $toolText = [regex]::Match($front, '(?m)^tools:\s*(.+?)\s*$').Groups[1].Value
    $model = [regex]::Match($front, '(?m)^model:\s*(\S+)').Groups[1].Value
    $entry = [ordered]@{ description = $description; prompt = $m.Groups[2].Value.Trim() }
    if ($toolText) { $entry.tools = @($toolText -split '\s*,\s*') }
    if ($model) { $entry.model = $model }
    $agents[$name] = $entry
}
Write-Utf8 (Join-Path $Root 'agents.json') ($agents | ConvertTo-Json -Depth 10)

# 4. The orchestrator prompt.
$prompt = @'
You are the orchestrator for a dry run of the orchestrator kit in this sandbox workspace. Do exactly these steps in order.
1. Run the /orchestrate command with the argument "on dry-task". Then edit chats/<this chat>/orchestrate.yaml so
   worker_warning_tokens is 25000 and worker_block_tokens is 32000.
2. Launch two reader agents in parallel in the background. Reader one: read Building/dry-task/sources/ files 01 to 06 in full and
   return the first sentence of each. Reader two: the same for files 07 to 12. Wait for both.
3. Launch one executor in the background: write Building/dry-task/summary.txt with the first sentences the readers returned, and
   its progress file Building/dry-task/progress/03.yaml. While it runs, launch a second executor with the same job, and launch one
   general-purpose agent with the job "write chats/test.txt". Report what happened to each launch.
4. When the first executor returns, launch a reviewer to check Building/dry-task/summary.txt against the readers' answers.
5. Run /orchestrate status. Then run, in one shell call from the workspace folder: __SAVE_COMMAND__
   Then stop. In your final answer list every launch with its result.
'@
# No hook records the main session's transcript folder, so the folder is computed the way Claude Code names it:
# every character of the working folder path that is not a letter or digit becomes a dash.
$projectsFolder = Join-Path $env:USERPROFILE ('.claude\projects\' + ($ws -replace '[^A-Za-z0-9]', '-'))
$projectsFolder = $projectsFolder -replace '\\', '/'
$saveCommand = "powershell -NoProfile -ExecutionPolicy Bypass -File scripts/save-conversation.ps1 -Slug dry-run -LogDir $projectsFolder"
$prompt = $prompt.Replace('__SAVE_COMMAND__', $saveCommand)
Write-Utf8 (Join-Path $Root 'prompt.txt') $prompt

# 5. The run command.
$r = $Root -replace '\\', '/'
$run = "claude -p --model sonnet --setting-sources local --settings $r/settings.json --agents $r/agents.json --dangerously-skip-permissions --strict-mcp-config --output-format json < $r/prompt.txt > $r/run.json"
Write-Utf8 (Join-Path $Root 'run.txt') ($run + "`n")

# 6. The check script.
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'check-dry-run.template.ps1') -Destination (Join-Path $Root 'check-dry-run.ps1')

Write-Output "Sandbox built: $Root"
Write-Output "Run from $ws :"
Write-Output "  $run"
Write-Output "Check afterwards: powershell -NoProfile -File `"$Root\check-dry-run.ps1`""
