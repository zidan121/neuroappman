Attribute VB_Name = "modNavigation"
Option Explicit

Public Function AppDataPath() As String
    Dim basePath As String
    basePath = Environ$("LOCALAPPDATA")
    If Len(basePath) = 0 Then basePath = App.Path
    AppDataPath = basePath & "\NEURO_APPMAN"
End Function
