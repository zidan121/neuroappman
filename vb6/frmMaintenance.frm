VERSION 5.00
Begin VB.Form frmMaintenance
   Caption         =   "NEURO APPMAN | Maintenance"
   ClientHeight    =   6600
   ClientWidth     =   9900
   StartUpPosition =   2
   Begin VB.CommandButton cmdDISM
      Caption         =   "DISM CHECKHEALTH"
      Height          =   600
      Left            =   600
      TabIndex        =   2
      Top             =   2400
      Width           =   3900
   End
   Begin VB.CommandButton cmdSFC
      Caption         =   "SFC /SCANNOW"
      Height          =   600
      Left            =   4800
      TabIndex        =   1
      Top             =   2400
      Width           =   3900
   End
   Begin VB.Label lblInfo
      Caption         =   "Perintah pemeriksaan Windows. Beberapa tindakan memerlukan hak Administrator dan dapat berjalan cukup lama."
      Height          =   1500
      Left            =   600
      Top             =   600
      Width           =   8700
   End
End
Attribute VB_Name = "frmMaintenance"
Attribute VB_PredeclaredId = True
Option Explicit

Private Sub cmdDISM_Click()
    If MsgBox("Jalankan DISM CheckHealth? Proses memeriksa component store Windows.", vbYesNo + vbQuestion, "Konfirmasi") = vbYes Then
        Call RunWindowsCommand("cmd.exe /k DISM.exe /Online /Cleanup-Image /CheckHealth", False)
    End If
End Sub

Private Sub cmdSFC_Click()
    If MsgBox("Jalankan SFC /scannow? Proses dapat memerlukan waktu dan hak Administrator.", vbYesNo + vbQuestion, "Konfirmasi") = vbYes Then
        Call RunWindowsCommand("cmd.exe /k sfc.exe /scannow", False)
    End If
End Sub
