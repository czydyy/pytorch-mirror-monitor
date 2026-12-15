' Silent launcher for Windows Task Scheduler (prevents PowerShell console window flash)
Dim shell, mode, scriptDir, psScript, cmd
If WScript.Arguments.Count < 1 Then WScript.Quit 2
mode = WScript.Arguments(0)
scriptDir = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
psScript = scriptDir & "\trigger_github_action.ps1"
cmd = "powershell.exe -NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File """ & psScript & """ -Mode " & mode
Set shell = CreateObject("WScript.Shell")
WScript.Quit shell.Run(cmd, 0, True)
