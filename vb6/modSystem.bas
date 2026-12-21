Attribute VB_Name = "modSystem"
Option Explicit

Public Function GetWindowsVersion() As String
    On Error GoTo Failed
    GetWindowsVersion = Environ$("OS")
    If Len(GetWindowsVersion) = 0 Then GetWindowsVersion = "Windows"
    Exit Function
Failed:
    GetWindowsVersion = "Windows"
End Function

Public Function GetMemorySummary() As String
    ' Placeholder until GlobalMemoryStatusEx API is added.
    GetMemorySummary = "Tersedia setelah modul memori diaktifkan"
End Function

Public Function GetSystemDriveSummary() As String
    ' Uses the system drive environment variable; detailed free-space
    ' reporting will be added in the next implementation phase.
    GetSystemDriveSummary = Environ$("SystemDrive")
    If Len(GetSystemDriveSummary) = 0 Then GetSystemDriveSummary = "N/A"
End Function
