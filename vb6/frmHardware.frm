VERSION 5.00
Begin VB.Form frmHardware
   Caption         =   "NEURO APPMAN | Hardware Test"
   ClientHeight    =   7200
   ClientWidth     =   10500
   KeyPreview      =   -1
   StartUpPosition =   2
   Begin VB.CommandButton cmdColor
      Caption         =   "TES WARNA LAYAR"
      Height          =   600
      Left            =   300
      TabIndex        =   3
      Top             =   5700
      Width           =   2700
   End
   Begin VB.CommandButton cmdBattery
      Caption         =   "INFO BATERAI"
      Height          =   600
      Left            =   3300
      TabIndex        =   2
      Top             =   5700
      Width           =   2700
   End
   Begin VB.CommandButton cmdSpeaker
      Caption         =   "TES SPEAKER"
      Height          =   600
      Left            =   6300
      TabIndex        =   4
      Top             =   5700
      Width           =   2700
   End
   Begin VB.Label lblResult
      Caption         =   "Klik area ini lalu tekan tombol keyboard untuk menguji tombol."
      Height          =   3600
      Left            =   300
      TabIndex        =   1
      Top             =   1500
      Width           =   9900
   End
   Begin VB.Label lblTitle
      Caption         =   "KEYBOARD TEST  |  Tekan tombol apa saja"
      Height          =   600
      Left            =   300
      Top             =   450
      Width           =   9900
   End
End
Attribute VB_Name = "frmHardware"
Attribute VB_PredeclaredId = True
Option Explicit
Private mColorIndex As Integer

Private Sub Form_KeyDown(KeyCode As Integer, Shift As Integer)
    lblResult.Caption = "Tombol terdeteksi: " & CStr(KeyCode) & "  |  " & Chr$(KeyCode)
End Sub

Private Sub cmdColor_Click()
    mColorIndex = mColorIndex + 1
    Select Case mColorIndex Mod 5
        Case 0: Me.BackColor = vbWhite
        Case 1: Me.BackColor = vbBlack
        Case 2: Me.BackColor = vbRed
        Case 3: Me.BackColor = vbGreen
        Case 4: Me.BackColor = vbBlue
    End Select
    lblResult.Caption = "Tes warna layar. Klik tombol lagi untuk mengganti warna."
End Sub

Private Sub cmdBattery_Click()
    On Error GoTo Failed
    Dim svc As Object, rows As Object, item As Object, msg As String
    Set svc = GetObject("winmgmts:\\.\root\cimv2")
    Set rows = svc.ExecQuery("SELECT EstimatedChargeRemaining, BatteryStatus FROM Win32_Battery")
    For Each item In rows
        msg = "Sisa baterai: " & CStr(item.EstimatedChargeRemaining) & "%" & vbCrLf & "Status kode: " & CStr(item.BatteryStatus)
        MsgBox msg, vbInformation, "Battery Information"
        Exit Sub
    Next
    MsgBox "Baterai tidak terdeteksi. Perangkat desktop biasanya tidak memiliki baterai.", vbInformation
    Exit Sub
Failed:
    MsgBox "Informasi baterai tidak tersedia: " & Err.Description, vbExclamation
End Sub

Private Sub cmdSpeaker_Click()
    Beep
    MsgBox "Perintah nada uji telah dikirim. Pastikan suara terdengar.", vbInformation, "Speaker Test"
End Sub
