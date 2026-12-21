VERSION 5.00
Begin VB.Form frmMain
   BackColor       =   &H00141414&
   BorderStyle     =   1  'Fixed Single
   Caption         =   "NEURO APPMAN | Windows Technician Toolkit"
   ClientHeight    =   9000
   ClientLeft      =   120
   ClientTop       =   450
   ClientWidth     =   15000
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   -1  'True
   ScaleHeight     =   9000
   ScaleWidth      =   15000
   StartUpPosition =   2  'CenterScreen
   Begin VB.Label lblStatus
      BackColor       =   &H001E1E1E&
      Caption         =   "  READY  |  LOCAL MODE  |  OFFLINE FIRST"
      ForeColor       =   &H0080D0FF&
      Height          =   420
      Left            =   300
      TabIndex        =   12
      Top             =   8400
      Width           =   14400
   End
   Begin VB.Label lblInfo
      BackColor       =   &H00202020&
      Caption         =   "Pilih salah satu modul di panel kiri untuk memulai."
      ForeColor       =   &H00D0D0D0&
      Height          =   900
      Left            =   3900
      TabIndex        =   11
      Top             =   2100
      Width           =   10200
   End
   Begin VB.Label lblMetric3
      BackColor       =   &H00262626&
      Caption         =   "DISK   |   Membaca..."
      ForeColor       =   &H00FFFFFF&
      Height          =   900
      Left            =   10800
      TabIndex        =   10
      Top             =   900
      Width           =   3000
   End
   Begin VB.Label lblMetric2
      BackColor       =   &H00262626&
      Caption         =   "MEMORY   |   Membaca..."
      ForeColor       =   &H00FFFFFF&
      Height          =   900
      Left            =   7350
      TabIndex        =   9
      Top             =   900
      Width           =   3000
   End
   Begin VB.Label lblMetric1
      BackColor       =   &H00262626&
      Caption         =   "SYSTEM   |   Windows"
      ForeColor       =   &H00FFFFFF&
      Height          =   900
      Left            =   3900
      TabIndex        =   8
      Top             =   900
      Width           =   3000
   End
   Begin VB.Label lblSection
      BackColor       =   &H001C1C1C&
      Caption         =   "  CONTROL CENTER"
      ForeColor       =   &H0080D0FF&
      Height          =   450
      Left            =   3900
      TabIndex        =   7
      Top             =   300
      Width           =   10200
   End
   Begin VB.CommandButton cmdExit
      Caption         =   "KELUAR"
      Height          =   540
      Left            =   300
      TabIndex        =   6
      Top             =   7650
      Width           =   3000
   End
   Begin VB.CommandButton cmdSettings
      Caption         =   "PENGATURAN"
      Height          =   540
      Left            =   300
      TabIndex        =   5
      Top             =   6900
      Width           =   3000
   End
   Begin VB.CommandButton cmdNetwork
      Caption         =   "NETWORK TOOLS"
      Height          =   540
      Left            =   300
      TabIndex        =   4
      Top             =   6150
      Width           =   3000
   End
   Begin VB.CommandButton cmdMaintenance
      Caption         =   "MAINTENANCE"
      Height          =   540
      Left            =   300
      TabIndex        =   3
      Top             =   5400
      Width           =   3000
   End
   Begin VB.CommandButton cmdHardware
      Caption         =   "HARDWARE TEST"
      Height          =   540
      Left            =   300
      TabIndex        =   2
      Top             =   4650
      Width           =   3000
   End
   Begin VB.CommandButton cmdSoftware
      Caption         =   "SOFTWARE CENTER"
      Height          =   540
      Left            =   300
      TabIndex        =   1
      Top             =   3900
      Width           =   3000
   End
   Begin VB.CommandButton cmdDashboard
      Caption         =   "DASHBOARD"
      Height          =   540
      Left            =   300
      TabIndex        =   0
      Top             =   3150
      Width           =   3000
   End
   Begin VB.Label lblBrand
      BackColor       =   &H00141414&
      Caption         =   "NEURO" & Chr(10) & "APPMAN"
      BeginProperty Font
         Name            =   "Arial"
         Size            =   18
         Charset         =   0
         Weight          =   700
         Underline       =   0   'False
         Italic          =   0   'False
         Strikethrough   =   0   'False
      EndProperty
      ForeColor       =   &H0080D0FF&
      Height          =   1050
      Left            =   300
      TabIndex        =   13
      Top             =   450
      Width           =   3000
   End
End
Attribute VB_Name = "frmMain"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
Option Explicit

Private Sub Form_Load()
    Me.Caption = "NEURO APPMAN | VB6 Edition"
    RefreshDashboard
End Sub

Private Sub RefreshDashboard()
    lblMetric1.Caption = "SYSTEM  |  " & GetWindowsVersion()
    lblMetric2.Caption = "MEMORY  |  " & GetMemorySummary()
    lblMetric3.Caption = "DISK  |  " & GetSystemDriveSummary()
End Sub

Private Sub ShowModule(ByVal title As String, ByVal description As String)
    lblSection.Caption = "  " & title
    lblInfo.Caption = description
    lblStatus.Caption = "  READY  |  " & title & "  |  LOCAL MODE"
End Sub

Private Sub cmdDashboard_Click()
    RefreshDashboard
    ShowModule "CONTROL CENTER", "NEURO APPMAN VB6 Edition siap digunakan. Modul akan diaktifkan bertahap."
End Sub

Private Sub cmdSoftware_Click()
    ShowModule "SOFTWARE CENTER", "Pustaka installer offline dari folder Software pada media NEURO APPMAN. Modul katalog sedang disiapkan."
End Sub

Private Sub cmdHardware_Click()
    ShowModule "HARDWARE TEST", "Rencana pengujian: keyboard, layar, baterai, kamera, speaker, WiFi, Bluetooth dan port."
End Sub

Private Sub cmdMaintenance_Click()
    ShowModule "MAINTENANCE", "Tools perawatan Windows akan ditambahkan dengan konfirmasi sebelum menjalankan tindakan."
End Sub

Private Sub cmdNetwork_Click()
    ShowModule "NETWORK TOOLS", "Informasi adapter, alamat IP, DNS, gateway dan utilitas jaringan lokal."
End Sub

Private Sub cmdSettings_Click()
    ShowModule "PENGATURAN", "Pengaturan aplikasi dan lokasi pustaka offline."
End Sub

Private Sub cmdExit_Click()
    Unload Me
End Sub
