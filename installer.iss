; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{0B0A85AB-7FBF-50F0-88F2-7F912BD5CB2E}
AppName=LED Karate
AppVersion={#AppVersion}
AppVerName=LED Karate {#AppVersion}
DefaultDirName={autopf}\LED Karate
DefaultGroupName=LED Karate
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDKarateSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDKarate.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDKarate\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Karate"; Filename: "{app}\LEDKarate.exe"
Name: "{autodesktop}\LED Karate"; Filename: "{app}\LEDKarate.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDKarate.exe"; Description: "&Play LED Karate now"; Flags: nowait postinstall skipifsilent
