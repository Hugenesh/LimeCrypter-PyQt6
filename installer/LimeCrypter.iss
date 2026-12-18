#define AppName "LimeCrypter"
#define AppVersion "1.0.0"
#define AppPublisher "Hugenesh"
#define AppExeName "LimeCrypter.exe"

[Setup]
AppId={{A0D8C43D-AD5B-4C2A-97AA-7D5B19B87E01}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={autopf}\LimeCrypter
DefaultGroupName={#AppName}
OutputDir=..\dist-installer
OutputBaseFilename=LimeCrypter-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64
UninstallDisplayIcon={app}\{#AppExeName}

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "..\dist\{#AppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Launch LimeCrypter"; Flags: postinstall nowait skipifsilent
