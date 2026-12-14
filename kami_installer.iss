[Setup]
AppId={{8E2C4A9B-5F71-4D32-9A63-7E4B1C8D2A10}
AppName=Kami
AppVersion=1.0.0
AppPublisher=MrNeoner
AppPublisherURL=https://github.com/MrNeoner/kami
DefaultDirName=D:\Kami
DefaultGroupName=Kami
AllowNoIcons=yes
OutputDir=D:\suite-build\kami
OutputBaseFilename=Kami_Setup
SetupIconFile=D:\suite-build\kami\icon.ico
UninstallDisplayIcon={app}\Kami.exe
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
DisableProgramGroupPage=yes

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "assocmd"; Description: "Открывать файлы .md в KAMI по умолчанию / Associate .md files with KAMI"; GroupDescription: "Ассоциации файлов / File Associations"

[Files]
Source: "D:\suite-build\kami\dist\KAMI\*"; DestDir: "{app}"; Excludes: "notes.json,config.json"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\Kami"; Filename: "{app}\Kami.exe"; IconFilename: "{app}\Kami.exe"
Name: "{userdesktop}\Kami"; Filename: "{app}\Kami.exe"; IconFilename: "{app}\Kami.exe"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Classes\KAMI.Document"; ValueType: string; ValueName: ""; ValueData: "KAMI Document"; Flags: uninsdeletekey; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\KAMI.Document\DefaultIcon"; ValueType: string; ValueName: ""; ValueData: """{app}\Kami.exe"",0"; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\KAMI.Document\shell\open"; ValueType: string; ValueName: "FriendlyAppName"; ValueData: "KAMI"; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\KAMI.Document\shell\open\command"; ValueType: string; ValueName: ""; ValueData: """{app}\Kami.exe"" ""%1"""; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\.md\OpenWithProgids"; ValueType: none; ValueName: "KAMI.Document"; Flags: uninsdeletevalue; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\.txt\OpenWithProgids"; ValueType: none; ValueName: "KAMI.Document"; Flags: uninsdeletevalue; Tasks: assocmd
Root: HKCU; Subkey: "Software\Classes\.md"; ValueType: string; ValueName: ""; ValueData: "KAMI.Document"; Tasks: assocmd

[Run]
Filename: "{app}\Kami.exe"; Description: "{cm:LaunchProgram,Kami}"; Flags: nowait postinstall skipifsilent
