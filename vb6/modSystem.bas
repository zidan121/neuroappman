Attribute VB_Name = "modSystem"
Option Explicit

Public Function GetWindowsVersion() As String
    On Error GoTo Failed
    Dim svc As Object, rows As Object, item As Object
    Set svc = GetObject("winmgmts:\\.\root\cimv2")
    Set rows = svc.ExecQuery("SELECT Caption, Version FROM Win32_OperatingSystem")
    For Each item In rows
        GetWindowsVersion = Trim$(CStr(item.Caption)) & " (" & CStr(item.Version) & ")"
        Exit Function
    Next
Failed:
    If Len(GetWindowsVersion) = 0 Then GetWindowsVersion = Environ$("OS")
End Function

Public Function GetMemorySummary() As String
    On Error GoTo Failed
    Dim svc As Object, rows As Object, item As Object
    Dim totalGB As Double, freeGB As Double
    Set svc = GetObject("winmgmts:\\.\root\cimv2")
    Set rows = svc.ExecQuery("SELECT TotalVisibleMemorySize, FreePhysicalMemory FROM Win32_OperatingSystem")
    For Each item In rows
        totalGB = CDbl(item.TotalVisibleMemorySize) / 1048576#
        freeGB = CDbl(item.FreePhysicalMemory) / 1048576#
        GetMemorySummary = Format$(totalGB - freeGB, "0.0") & " / " & Format$(totalGB, "0.0") & " GB used"
        Exit Function
    Next
Failed:
    If Len(GetMemorySummary) = 0 Then GetMemorySummary = "Tidak tersedia"
End Function

Public Function GetSystemDriveSummary() As String
    On Error GoTo Failed
    Dim svc As Object, rows As Object, item As Object
    Dim driveName As String, totalGB As Double, freeGB As Double
    driveName = Environ$("SystemDrive")
    If Len(driveName) = 0 Then driveName = "C:"
    Set svc = GetObject("winmgmts:\\.\root\cimv2")
    Set rows = svc.ExecQuery("SELECT Size, FreeSpace FROM Win32_LogicalDisk WHERE DeviceID='" & driveName & "'")
    For Each item In rows
        totalGB = CDbl(item.Size) / 1073741824#
        freeGB = CDbl(item.FreeSpace) / 1073741824#
        GetSystemDriveSummary = driveName & "  " & Format$(freeGB, "0.0") & " GB free"
        Exit Function
    Next
Failed:
    If Len(GetSystemDriveSummary) = 0 Then GetSystemDriveSummary = Environ$("SystemDrive") & " (N/A)"
End Function

Public Function GetComputerName() As String
    GetComputerName = Environ$("COMPUTERNAME")
End Function

Public Function GetProcessorName() As String
    On Error GoTo Failed
    Dim svc As Object, rows As Object, item As Object
    Set svc = GetObject("winmgmts:\\.\root\cimv2")
    Set rows = svc.ExecQuery("SELECT Name FROM Win32_Processor")
    For Each item In rows
        GetProcessorName = Trim$(CStr(item.Name))
        Exit Function
    Next
Failed:
    If Len(GetProcessorName) = 0 Then GetProcessorName = "Tidak tersedia"
End Function

Public Function RunWindowsCommand(ByVal commandLine As String, Optional ByVal waitForExit As Boolean = False) As Long
    On Error GoTo Failed
    Dim shellObject As Object
    Set shellObject = CreateObject("WScript.Shell")
    RunWindowsCommand = shellObject.Run(commandLine, 1, waitForExit)
    Exit Function
Failed:
    RunWindowsCommand = -1
End Function
