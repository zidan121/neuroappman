VERSION 5.00
Begin VB.Form frmNetwork
   Caption         =   "NEURO APPMAN | Network Tools"
   ClientHeight    =   6600
   ClientWidth     =   9900
   StartUpPosition =   2
   Begin VB.CommandButton cmdFlush
      Caption         =   "FLUSH DNS"
      Height          =   600
      Left            =   6600
      TabIndex        =   3
      Top             =   5400
      Width           =   2700
   End
   Begin VB.CommandButton cmdPing
      Caption         =   "PING 1.1.1.1"
      Height          =   600
      Left            =   3600
      TabIndex        =   2
      Top             =   5400
      Width           =   2700
   End
   Begin VB.CommandButton cmdIP
      Caption         =   "IPCONFIG /ALL"
      Height          =   600
      Left            =   600
      TabIndex        =   1
      Top             =   5400
      Width           =   2700
   End
   Begin VB.Label lblInfo
      Caption         =   "Utilitas jaringan dijalankan melalui jendela Command Prompt Windows."
      Height          =   3600
      Left            =   600
      Top             =   600
      Width           =   8700
   End
End
Attribute VB_Name = "frmNetwork"
Attribute VB_PredeclaredId = True
Option Explicit

Private Sub cmdIP_Click()
    Call RunWindowsCommand("cmd.exe /k ipconfig /all", False)
End Sub

Private Sub cmdPing_Click()
    Call RunWindowsCommand("cmd.exe /k ping 1.1.1.1 -n 8", False)
End Sub

Private Sub cmdFlush_Click()
    If MsgBox("Bersihkan cache DNS Windows sekarang?", vbYesNo + vbQuestion, "Konfirmasi") = vbYes Then
        Call RunWindowsCommand("cmd.exe /k ipconfig /flushdns", False)
    End If
End Sub
