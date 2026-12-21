Unicode True
ManifestDPIAware True

!include "MUI2.nsh"
!include "LogicLib.nsh"
!include "x64.nsh"

Name "JARVIS v0.1.0"
OutFile "Output\JARVIS-v0.1.0-Setup-NSIS.exe"
InstallDir "$LOCALAPPDATA\Programs\HR-Presents\JARVIS"
RequestExecutionLevel user
SetCompressor /SOLID lzma

VIProductVersion "0.1.0.0"
VIAddVersionKey "ProductName" "JARVIS"
VIAddVersionKey "CompanyName" "HR-Presents"
VIAddVersionKey "FileDescription" "JARVIS Functional Prototype Installer"
VIAddVersionKey "FileVersion" "0.1.0"
VIAddVersionKey "ProductVersion" "0.1.0"
VIAddVersionKey "LegalCopyright" "See bundled license and third-party notices"

!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_RUN "$INSTDIR\Launch-JARVIS.cmd"
!define MUI_FINISHPAGE_RUN_NOTCHECKED

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "JARVIS\OpenJarvis\LICENSE"
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_UNPAGE_FINISH
!insertmacro MUI_LANGUAGE "English"

Function .onInit
    ${IfNot} ${RunningX64}
        MessageBox MB_ICONSTOP "JARVIS requires 64-bit Windows."
        Abort
    ${EndIf}
    SetShellVarContext current
FunctionEnd

Section "JARVIS Application (required)" SEC_APP
    SectionIn RO
    SetOutPath "$INSTDIR"
    File /r "JARVIS\*"

    WriteUninstaller "$INSTDIR\Uninstall-JARVIS.exe"

    CreateDirectory "$SMPROGRAMS\JARVIS"
    CreateShortcut "$SMPROGRAMS\JARVIS\JARVIS.lnk" "$INSTDIR\Launch-JARVIS.cmd"
    CreateShortcut "$SMPROGRAMS\JARVIS\Repair Dependencies.lnk" "$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" '-NoProfile -ExecutionPolicy RemoteSigned -File "$INSTDIR\Install-JARVIS.ps1"'
    CreateShortcut "$SMPROGRAMS\JARVIS\Uninstall JARVIS.lnk" "$INSTDIR\Uninstall-JARVIS.exe"

    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "DisplayName" "JARVIS v0.1.0"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "DisplayVersion" "0.1.0"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "Publisher" "HR-Presents"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "InstallLocation" "$INSTDIR"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "UninstallString" '"$INSTDIR\Uninstall-JARVIS.exe"'
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "URLInfoAbout" "https://github.com/HR-Presents/Jarvis"
    WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS" "NoModify" 1
SectionEnd

Section "Install runtime dependencies" SEC_RUNTIME
    SetOutPath "$INSTDIR"
    DetailPrint "Installing and validating JARVIS dependencies..."

    ExecWait '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy RemoteSigned -File "$INSTDIR\Install-JARVIS.ps1"' $0

    ${If} $0 != 0
        MessageBox MB_ICONSTOP "Runtime installation failed. Use Repair Dependencies before launching JARVIS."
        SetErrorLevel 1
        Abort
    ${EndIf}
SectionEnd

Section "Desktop shortcut" SEC_DESKTOP
    CreateShortcut "$DESKTOP\JARVIS.lnk" "$INSTDIR\Launch-JARVIS.cmd"
SectionEnd

Section "Uninstall"
    SetShellVarContext current

    Delete "$DESKTOP\JARVIS.lnk"
    Delete "$SMPROGRAMS\JARVIS\JARVIS.lnk"
    Delete "$SMPROGRAMS\JARVIS\Repair Dependencies.lnk"
    Delete "$SMPROGRAMS\JARVIS\Uninstall JARVIS.lnk"
    RMDir "$SMPROGRAMS\JARVIS"

    DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\HR-Presents-JARVIS"

    Delete "$INSTDIR\Launch-JARVIS.cmd"
    Delete "$INSTDIR\Start-JARVIS.cmd"
    Delete "$INSTDIR\Install-JARVIS.ps1"
    Delete "$INSTDIR\Uninstall-JARVIS.exe"

    MessageBox MB_ICONINFORMATION "JARVIS registration and shortcuts removed. Remaining files and workspace data are preserved at $INSTDIR."
SectionEnd