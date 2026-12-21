VERSION 5.00
Begin VB.Form frmSoftware
   Caption         =   "NEURO APPMAN | Software Center Offline"
   ClientHeight    =   7200
   ClientWidth     =   10500
   StartUpPosition =   2
   Begin VB.CommandButton cmdInstall
      Caption         =   "JALANKAN INSTALLER"
      Height          =   540
      Left            =   7200
      TabIndex        =   2
      Top             =   6300
      Width           =   2700
   End
   Begin VB.CommandButton cmdRefresh
      Caption         =   "SCAN ULANG"
      Height          =   540
      Left            =   4200
      TabIndex        =   1
      Top             =   6300
      Width           =   2400
   End
   Begin VB.ListBox lstSoftware
      Height          =   5100
      Left            =   300
      TabIndex        =   0
      Top             =   900
      Width           =   9900
   End
   Begin VB.Label lblInfo
      Caption         =   "Installer EXE/MSI yang ditemukan pada folder Software."
      Height          =   600
      Left            =   300
      Top             =   150
      Width           =   9900
   End
End
Attribute VB_Name = "frmSoftware"
Attribute VB_PredeclaredId = True
Option Explicit
Private mPaths As Collection

Private Sub Form_Load()
    ScanSoftware
End Sub

Private Sub cmdRefresh_Click()
    ScanSoftware
End Sub

Private Sub ScanSoftware()
    On Error GoTo Failed
    Dim fso As Object, root As Object
    Set mPaths = New Collection
    lstSoftware.Clear
    Set fso = CreateObject("Scripting.FileSystemObject")
    If fso.FolderExists(App.Path & "\Software") Then
        Set root = fso.GetFolder(App.Path & "\Software")
        ScanFolder root, fso
    End If
    lblInfo.Caption = CStr(lstSoftware.ListCount) & " installer ditemukan di " & App.Path & "\Software"
    If lstSoftware.ListCount = 0 Then lstSoftware.AddItem "(Belum ada installer. Masukkan file EXE/MSI ke folder Software.)"
    Exit Sub
Failed:
    lblInfo.Caption = "Gagal membaca folder Software: " & Err.Description
End Sub

Private Sub ScanFolder(ByVal folder As Object, ByVal fso As Object)
    Dim file As Object, subFolder As Object, ext As String
    For Each file In folder.Files
        ext = LCase$(fso.GetExtensionName(file.Name))
        If ext = "exe" Or ext = "msi" Then
            lstSoftware.AddItem file.Name & "   [" & folder.Name & "]"
            mPaths.Add CStr(file.Path)
        End If
    Next
    For Each subFolder In folder.SubFolders
        ScanFolder subFolder, fso
    Next
End Sub

Private Sub cmdInstall_Click()
    On Error GoTo Failed
    Dim installer As String, answer As VbMsgBoxResult, cmd As String
    If lstSoftware.ListIndex < 0 Or mPaths Is Nothing Then
        MsgBox "Pilih installer terlebih dahulu.", vbInformation
        Exit Sub
    End If
    If lstSoftware.ListIndex >= mPaths.Count Then Exit Sub
    installer = CStr(mPaths(lstSoftware.ListIndex + 1))
    answer = MsgBox("Jalankan installer berikut?" & vbCrLf & installer & vbCrLf & vbCrLf & "Pastikan file berasal dari sumber tepercaya.", vbYesNo + vbQuestion, "Konfirmasi")
    If answer <> vbYes Then Exit Sub
    If LCase$(Right$(installer, 4)) = ".msi" Then
        cmd = "msiexec.exe /i " & Chr$(34) & installer & Chr$(34)
    Else
        cmd = Chr$(34) & installer & Chr$(34)
    End If
    Call RunWindowsCommand(cmd, False)
    Exit Sub
Failed:
    MsgBox "Tidak dapat menjalankan installer: " & Err.Description, vbExclamation
End Sub
